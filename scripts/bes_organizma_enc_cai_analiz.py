"""
Beş organizmada (P. falciparum, S. cerevisiae, E. coli, H. sapiens, S. coelicolor)
karşılaştırmalı ENC–GC3s ve CAI analiz betiği (beş organizmada uyumlu başlangıç
kodonu ve ENC eksik-veri kuralı ile).

Çıktılar:
- results/tables/bes_organizma_enc_cai_ozet.csv
- results/tables/bes_organizma_karsilastirma_ozet.csv
- results/tables/bes_organizma_cai_istatistik.csv
- results/tables/streptomyces_ribozomal_genler.csv
- results/tables/bes_organizma_ribozomal_genler.csv
- results/figures/bes_organizma_enc_gc3s_karsilastirma.png
- results/figures/bes_organizma_cai_dagilimi.png
"""

import glob
import gzip
import math
import os
import re
import subprocess
import urllib.request
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu

HEADERS = {"User-Agent": "Mozilla/5.0"}
STOPS = {"TAA", "TAG", "TGA"}

AA_CODONS = {
    "F": ["TTT", "TTC"], "Y": ["TAT", "TAC"], "H": ["CAT", "CAC"], "Q": ["CAA", "CAG"],
    "N": ["AAT", "AAC"], "K": ["AAA", "AAG"], "D": ["GAT", "GAC"], "E": ["GAA", "GAG"],
    "C": ["TGT", "TGC"], "I": ["ATT", "ATC", "ATA"],
    "V": ["GTT", "GTC", "GTA", "GTG"], "P": ["CCT", "CCC", "CCA", "CCG"],
    "T": ["ACT", "ACC", "ACA", "ACG"], "A": ["GCT", "GCC", "GCA", "GCG"],
    "G": ["GGT", "GGC", "GGA", "GGG"],
    "L": ["TTA", "TTG", "CTT", "CTC", "CTA", "CTG"],
    "S": ["TCT", "TCC", "TCA", "TCG", "AGT", "AGC"],
    "R": ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"],
}
SYN_CODONS = {c for cs in AA_CODONS.values() for c in cs}
DEG_GROUPS = {2: [], 3: [], 4: [], 6: []}
for _aa, _cs in AA_CODONS.items():
    DEG_GROUPS[len(_cs)].append(_cs)

ORDER = [
    "P. falciparum 3D7",
    "S. cerevisiae S288C",
    "E. coli K-12",
    "H. sapiens (MANE)",
    "S. coelicolor A3(2)",
]
COLORS = {
    "P. falciparum 3D7": "#e74c3c",
    "S. cerevisiae S288C": "#f39c12",
    "E. coli K-12": "#27ae60",
    "H. sapiens (MANE)": "#2980b9",
    "S. coelicolor A3(2)": "#8e44ad",
}


def find_repo_root():
    candidates = [os.getcwd()]
    if "__file__" in globals():
        script_dir = os.path.dirname(os.path.abspath(__file__))
        candidates.extend([script_dir, os.path.dirname(script_dir)])

    for path in candidates:
        if os.path.isfile(os.path.join(path, "streptomyces_CDS_temiz.fna")):
            return path

    clone_dir = os.path.join(os.getcwd(), "bioinformatics-codon-usage")
    if not os.path.isdir(clone_dir):
        subprocess.run(
            ["git", "clone", "--depth", "1",
             "https://github.com/vefardacam/bioinformatics-codon-usage.git", clone_dir],
            check=True,
        )
    return clone_dir


def fetch_url(url, dest):
    if os.path.isfile(dest) and os.path.getsize(dest) > 1000:
        return dest
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=120) as r, open(dest + ".part", "wb") as f:
        while True:
            chunk = r.read(1024 * 256)
            if not chunk:
                break
            f.write(chunk)
    os.replace(dest + ".part", dest)
    return dest


def fetch_ncbi_cds(base_url, acc_prefix, dest):
    if os.path.isfile(dest) and os.path.getsize(dest) > 1000:
        return dest
    html = urllib.request.urlopen(
        urllib.request.Request(base_url, headers=HEADERS), timeout=60
    ).read().decode("utf-8", "ignore")
    dirs = re.findall(rf'href="({re.escape(acc_prefix)}[^"/]+/)"', html)
    if not dirs:
        raise RuntimeError(f"NCBI klasoru bulunamadi: {base_url} ({acc_prefix})")
    sub_url = base_url.rstrip("/") + "/" + sorted(set(dirs))[-1]
    sub_html = urllib.request.urlopen(
        urllib.request.Request(sub_url, headers=HEADERS), timeout=60
    ).read().decode("utf-8", "ignore")
    files = re.findall(r'href="([^"]+_cds_from_genomic\.fna\.gz)"', sub_html)
    if not files:
        raise RuntimeError(f"CDS dosyasi bulunamadi: {sub_url}")
    return fetch_url(sub_url + files[0], dest)


def read_fasta(path):
    opener = gzip.open if path.endswith(".gz") else open
    records, h, parts = [], None, []
    with opener(path, "rt", encoding="utf-8-sig", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if h is not None:
                    records.append((h, "".join(parts).upper()))
                h, parts = line[1:], []
            else:
                parts.append(line)
        if h is not None:
            records.append((h, "".join(parts).upper()))
    return records


def filter_cds(records, allow_alt_starts=False, drop_mito=False):
    starts = {"ATG", "GTG", "TTG"} if allow_alt_starts else {"ATG"}
    clean = []
    for h, s in records:
        low = h.lower()
        if "pseudo=true" in low:
            continue
        if drop_mito and ("nc_001224" in low or "chromosome=mt" in low):
            continue
        if len(s) < 6 or len(s) % 3 != 0:
            continue
        if s[:3] not in starts or s[-3:] not in STOPS:
            continue
        if not (set(s) <= {"A", "T", "G", "C"}):
            continue
        if any(s[i:i + 3] in STOPS for i in range(3, len(s) - 3, 3)):
            continue
        clean.append((h, s))
    return clean


def calc_enc(counts):
    f_vals = {2: [], 3: [], 4: [], 6: []}
    for deg, fams in DEG_GROUPS.items():
        for cs in fams:
            n = sum(counts[c] for c in cs)
            if n >= 2:
                ss = sum((counts[c] / n) ** 2 for c in cs)
                f_hat = (n * ss - 1.0) / (n - 1.0)
                if f_hat > 0:
                    f_vals[deg].append(f_hat)
    fb = {k: (float(np.mean(v)) if v else None) for k, v in f_vals.items()}
    if fb[3] is None and fb[2] and fb[4]:
        fb[3] = 0.5 * (fb[2] + fb[4])
    for k in (2, 3, 4, 6):
        if fb[k] is None or fb[k] <= 0:
            fb[k] = 1.0 / k
    enc = 2.0 + 9.0 / fb[2] + 1.0 / fb[3] + 5.0 / fb[4] + 3.0 / fb[6]
    return float(min(61.0, max(20.0, enc)))


def parse_header_meta(h):
    def get_tag(tag):
        m = re.search(rf"\[{tag}=([^\]]+)\]", h)
        return m.group(1) if m else ""
    return {
        "gen_id": h.split()[0],
        "locus_tag": get_tag("locus_tag"),
        "gene": get_tag("gene"),
        "protein": get_tag("protein"),
        "baslik": h,
    }


def analyze_organism(org_label, clean_records, is_ribo_fn):
    gene_counts, ribo_total, rows, ribo_meta = [], Counter(), [], []
    for h, s in clean_records:
        gid = h.split()[0]
        is_ribo = bool(is_ribo_fn(h))
        cds_no_stop = s[:-3]
        codons_all = [s[i:i + 3] for i in range(0, len(s) - 3, 3)]
        codons_body = [s[i:i + 3] for i in range(3, len(s) - 3, 3)]
        c_body = Counter(codons_body)
        syn_list = [c for c in codons_body if c in SYN_CODONS]
        if is_ribo:
            ribo_total.update(c_body)
        gene_counts.append(syn_list)
        gc3s_val = (
            sum(1 for c in syn_list if c[2] in ("G", "C")) / len(syn_list)
            if len(syn_list) > 0 else np.nan
        )
        row = {
            "organizma": org_label,
            "gen_id": gid,
            "ribozomal_mi": is_ribo,
            "uzunluk_bp": len(s),
            "GC": (cds_no_stop.count("G") + cds_no_stop.count("C")) / len(cds_no_stop),
            "GC3": sum(1 for c in codons_all if c[2] in ("G", "C")) / len(codons_all),
            "GC3s": gc3s_val,
            "ENC": calc_enc(c_body),
        }
        rows.append(row)
        if is_ribo:
            ribo_meta.append((len(rows) - 1, parse_header_meta(h)))

    weights = {}
    for _aa, cs in AA_CODONS.items():
        vals = [ribo_total[c] if ribo_total[c] > 0 else 0.5 for c in cs]
        mx = max(vals)
        for c, v in zip(cs, vals):
            weights[c] = v / mx

    for row, syn_list in zip(rows, gene_counts):
        if len(syn_list) > 0:
            row["CAI"] = float(math.exp(sum(math.log(weights[c]) for c in syn_list) / len(syn_list)))
        else:
            row["CAI"] = np.nan

    ribo_rows = []
    for row_idx, meta in ribo_meta:
        r = rows[row_idx]
        ribo_rows.append({
            "organizma": org_label,
            "gen_id": meta["gen_id"],
            "locus_tag": meta["locus_tag"],
            "gene": meta["gene"],
            "protein": meta["protein"],
            "uzunluk_bp": r["uzunluk_bp"],
            "GC3s": round(r["GC3s"], 6) if pd.notna(r["GC3s"]) else np.nan,
            "ENC": round(r["ENC"], 6),
            "CAI": round(r["CAI"], 6) if pd.notna(r["CAI"]) else np.nan,
            "baslik": meta["baslik"],
        })
    return pd.DataFrame(rows), pd.DataFrame(ribo_rows)


def fmt_p(p):
    if p < 1e-10:
        return "p < 1e-10"
    if p < 0.001:
        return f"p = {p:.2e}"
    return f"p = {p:.4f}"


def main():
    repo_root = find_repo_root()
    out_dir = os.getcwd()
    tables_dir = os.path.join(out_dir, "results", "tables")
    figures_dir = os.path.join(out_dir, "results", "figures")
    cache_dir = os.path.join(out_dir, "_tmp_cds_cache")
    os.makedirs(tables_dir, exist_ok=True)
    os.makedirs(figures_dir, exist_ok=True)
    os.makedirs(cache_dir, exist_ok=True)

    print("1/5: E. coli K-12 isleniyor...")
    ecoli_path = fetch_ncbi_cds(
        "https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/",
        "GCF_000005845.2",
        os.path.join(cache_dir, "ecoli_GCF_000005845.2_cds.fna.gz"),
    )
    bad_ecoli = (
        "transferase", "kinase", "factor", "methyl", "synthase", "silencing",
        "assembly", "biogenesis", "acetyl", "modif", "hibernation", "modulation",
        "chaperone", "rescue", "peptidase", "protease", "hydrolase", "maturation", "regulator"
    )
    df_ecoli, ribo_ecoli = analyze_organism(
        "E. coli K-12",
        filter_cds(read_fasta(ecoli_path), allow_alt_starts=True),
        lambda h: ("ribosomal subunit protein" in h.lower() or "ribosomal protein" in h.lower())
                  and not any(b in h.lower() for b in bad_ecoli),
    )

    print("2/5: S. cerevisiae S288C isleniyor...")
    yeast_matches = glob.glob(os.path.join(repo_root, "*GCF_000146045.2*cds*.fna.gz"))
    yeast_path = yeast_matches[0] if yeast_matches else fetch_ncbi_cds(
        "https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/146/045/",
        "GCF_000146045.2",
        os.path.join(cache_dir, "yeast_GCF_000146045.2_cds.fna.gz"),
    )
    bad_yeast = (
        "mitochondri", "mitoribosom", "37s", "54s", "mrpl", "mrps", "rsm", "img",
        "transferase", "kinase", "factor", "biogenesis", "assembly", "processing",
        "like", "methyl", "chaperone", "export", "maturation", "regulator", "deubiquitin"
    )
    df_yeast, ribo_yeast = analyze_organism(
        "S. cerevisiae S288C",
        filter_cds(read_fasta(yeast_path), allow_alt_starts=False, drop_mito=True),
        lambda h: ("ribosomal" in h.lower() and "protein" in h.lower())
                  and any(k in h.lower() for k in ("40s", "60s", "[gene=rpl", "[gene=rps", "[gene=rpp"))
                  and not any(b in h.lower() for b in bad_yeast),
    )

    print("3/5: P. falciparum 3D7 isleniyor...")
    pf_path = fetch_ncbi_cds(
        "https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/002/765/",
        "GCF_000002765.6",
        os.path.join(cache_dir, "pfalciparum_GCF_000002765.6_cds.fna.gz"),
    )
    bad_pf = (
        "mitochondri", "apicoplast", "organellar", "plastid", "30s", "50s",
        "transferase", "kinase", "factor", "methyl", "synthase", "silencing",
        "assembly", "biogenesis", "like", "processing", "maturation", "chaperone"
    )
    df_pf, ribo_pf = analyze_organism(
        "P. falciparum 3D7",
        filter_cds(read_fasta(pf_path), allow_alt_starts=False),
        lambda h: ("ribosomal protein" in h.lower() or "ribosomal subunit protein" in h.lower())
                  and not any(b in h.lower() for b in bad_pf),
    )

    print("4/5: H. sapiens (MANE Select) isleniyor...")
    mane_base = "https://ftp.ncbi.nlm.nih.gov/refseq/MANE/MANE_human/current/"
    mane_html = urllib.request.urlopen(
        urllib.request.Request(mane_base, headers=HEADERS), timeout=60
    ).read().decode("utf-8", "ignore")
    mane_files = re.findall(r'href="(MANE\.GRCh38\.[^"]+summary\.txt\.gz)"', mane_html)
    mane_path = fetch_url(mane_base + mane_files[0], os.path.join(cache_dir, "mane_summary.txt.gz"))
    mane_df = pd.read_csv(mane_path, sep="\t", compression="gzip")
    mane_sel = mane_df[mane_df["MANE_status"] == "MANE Select"]
    mane_info = {
        str(r["Ensembl_nuc"]).strip().split(".")[0]: (str(r["symbol"]), str(r["name"]))
        for _, r in mane_sel.iterrows()
        if str(r["Ensembl_nuc"]).strip() and str(r["Ensembl_nuc"]).strip() != "nan"
    }

    human_cds_path = os.path.join(cache_dir, "Homo_sapiens.GRCh38.cds.all.fa.gz")
    for ens_url in (
        "https://ftp.ensembl.org/pub/current_fasta/homo_sapiens/cds/Homo_sapiens.GRCh38.cds.all.fa.gz",
        "https://ftp.ensembl.org/pub/release-116/fasta/homo_sapiens/cds/Homo_sapiens.GRCh38.cds.all.fa.gz",
    ):
        try:
            fetch_url(ens_url, human_cds_path)
            break
        except Exception:
            continue
    if not (os.path.isfile(human_cds_path) and os.path.getsize(human_cds_path) > 1000):
        raise RuntimeError("Insan CDS dosyasi indirilemedi.")

    seen_enst, human_raw = set(), []
    for h, s in read_fasta(human_cds_path):
        ebase = h.split()[0].split(".")[0]
        if ebase in mane_info and ebase not in seen_enst:
            seen_enst.add(ebase)
            sym, desc = mane_info[ebase]
            human_raw.append((f"{h.split()[0]} [gene={sym}] [protein={desc}]", s))

    bad_hum = ("like", "kinase", "transferase", "assembly", "biogenesis", "factor", "pseudogene", "modifying")
    df_human, ribo_human = analyze_organism(
        "H. sapiens (MANE)",
        filter_cds(human_raw, allow_alt_starts=False),
        lambda h: "ribosomal protein" in h.lower() and not any(b in h.lower() for b in bad_hum),
    )

    print("5/5: S. coelicolor A3(2) isleniyor (ortak kurallarla)...")
    strep_path = os.path.join(repo_root, "streptomyces_CDS_temiz.fna")
    bad_strep = (
        "transferase", "kinase", "factor", "methyl", "synthase", "silencing",
        "assembly", "biogenesis", "acetyl", "modif", "hibernation", "modulation",
        "chaperone", "rescue", "peptidase", "protease", "hydrolase", "maturation", "regulator"
    )
    df_strep, ribo_strep = analyze_organism(
        "S. coelicolor A3(2)",
        filter_cds(read_fasta(strep_path), allow_alt_starts=True),
        lambda h: ("ribosomal subunit protein" in h.lower() or "ribosomal protein" in h.lower())
                  and not any(b in h.lower() for b in bad_strep),
    )

    all_df = pd.concat([df_pf, df_yeast, df_ecoli, df_human, df_strep], ignore_index=True)
    for col in ("GC", "GC3", "GC3s", "ENC", "CAI"):
        all_df[col] = all_df[col].round(6)
    all_df.to_csv(os.path.join(tables_dir, "bes_organizma_enc_cai_ozet.csv"), index=False)

    ribo_all = pd.concat([ribo_pf, ribo_yeast, ribo_ecoli, ribo_human, ribo_strep], ignore_index=True)
    ribo_strep.to_csv(os.path.join(tables_dir, "streptomyces_ribozomal_genler.csv"), index=False)
    ribo_all.to_csv(os.path.join(tables_dir, "bes_organizma_ribozomal_genler.csv"), index=False)

    summary_rows, stats_rows, p_map = [], [], {}
    for org in ORDER:
        sub = all_df[all_df["organizma"] == org]
        ribo = sub[sub["ribozomal_mi"]]
        other = sub[~sub["ribozomal_mi"]]
        _, p_val = mannwhitneyu(ribo["CAI"].dropna(), other["CAI"].dropna(), alternative="two-sided")
        p_map[org] = p_val
        summary_rows.append({
            "Organizma": org,
            "Gen": len(sub),
            "Ribo": len(ribo),
            "GC3s_ort(%)": round(sub["GC3s"].mean() * 100, 2),
            "ENC_ort": round(sub["ENC"].mean(), 2),
            "ENC_ribo": round(ribo["ENC"].mean(), 2),
            "CAI_genel": round(sub["CAI"].mean(), 4),
            "CAI_ribo": round(ribo["CAI"].mean(), 4),
        })
        stats_rows.append({
            "Organizma": org,
            "Gen_sayisi": len(sub),
            "Ribo_sayisi": len(ribo),
            "CAI_genel_ort": round(sub["CAI"].mean(), 4),
            "CAI_diger_ort": round(other["CAI"].mean(), 4),
            "CAI_diger_medyan": round(other["CAI"].median(), 4),
            "CAI_ribo_ort": round(ribo["CAI"].mean(), 4),
            "CAI_ribo_medyan": round(ribo["CAI"].median(), 4),
            "Fark_ribo_diger": round(ribo["CAI"].mean() - other["CAI"].mean(), 4),
            "MWU_p": f"{p_val:.2e}",
        })

    sum_df = pd.DataFrame(summary_rows)
    stats_df = pd.DataFrame(stats_rows)
    sum_df.to_csv(os.path.join(tables_dir, "bes_organizma_karsilastirma_ozet.csv"), index=False)
    stats_df.to_csv(os.path.join(tables_dir, "bes_organizma_cai_istatistik.csv"), index=False)

    s_grid = np.linspace(0.01, 0.99, 400)
    wright_curve = 2.0 + s_grid + 29.0 / (s_grid ** 2 + (1.0 - s_grid) ** 2)

    fig1, axes1 = plt.subplots(2, 3, figsize=(16, 10), dpi=300)
    axes1 = axes1.flatten()
    for idx, org in enumerate(ORDER):
        ax = axes1[idx]
        sub = all_df[all_df["organizma"] == org]
        other, ribo = sub[~sub["ribozomal_mi"]], sub[sub["ribozomal_mi"]]
        ax.scatter(other["GC3s"], other["ENC"], s=6, alpha=0.18, color="#7f8c8d", label="Diğer genler", rasterized=True)
        ax.scatter(ribo["GC3s"], ribo["ENC"], s=20, alpha=0.9, color=COLORS[org], edgecolor="black", linewidth=0.3,
                   label=f"Ribozomal genler (n={len(ribo)})")
        ax.plot(s_grid, wright_curve, color="black", linestyle="--", linewidth=1.5, label="Wright eğrisi")
        ax.set_title(f"{org} (n={len(sub)})", fontsize=11, fontweight="bold")
        ax.set_xlabel("GC3s")
        ax.set_ylabel("Etkin Kodon Sayısı (ENC)")
        ax.set_xlim(0.0, 1.0)
        ax.set_ylim(20, 63)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8, loc="lower left", frameon=True)

    ax_all = axes1[5]
    for org in ORDER:
        sub = all_df[all_df["organizma"] == org]
        samp = sub.sample(min(len(sub), 2500), random_state=42)
        ax_all.scatter(samp["GC3s"], samp["ENC"], s=6, alpha=0.22, color=COLORS[org], rasterized=True)
        ax_all.scatter(sub["GC3s"].mean(), sub["ENC"].mean(), s=95, color=COLORS[org],
                       edgecolor="black", linewidth=1.0, zorder=5, label=org)
    ax_all.plot(s_grid, wright_curve, color="black", linestyle="--", linewidth=1.8, label="Wright eğrisi", zorder=6)
    ax_all.set_title("5 Organizma Karşılaştırması (Genel Dağılım + Ortalamalar)", fontsize=11, fontweight="bold")
    ax_all.set_xlabel("GC3s")
    ax_all.set_ylabel("Etkin Kodon Sayısı (ENC)")
    ax_all.set_xlim(0.0, 1.0)
    ax_all.set_ylim(20, 63)
    ax_all.grid(alpha=0.25)
    ax_all.legend(fontsize=8, loc="lower left", frameon=True)
    fig1.suptitle("Beş Organizmada ENC – GC3s Dağılımı ve Wright Eğrisi Karşılaştırması", fontsize=14, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig1.savefig(os.path.join(figures_dir, "bes_organizma_enc_gc3s_karsilastirma.png"), dpi=300)
    plt.close(fig1)

    fig2, axes2 = plt.subplots(2, 3, figsize=(16, 10), dpi=300)
    axes2 = axes2.flatten()
    bins = np.linspace(0.0, 1.0, 36)
    for idx, org in enumerate(ORDER):
        ax = axes2[idx]
        sub = all_df[all_df["organizma"] == org]
        other = sub[~sub["ribozomal_mi"]]["CAI"].dropna()
        ribo = sub[sub["ribozomal_mi"]]["CAI"].dropna()
        ax.hist(other, bins=bins, density=True, alpha=0.45, color="#95a5a6",
                edgecolor="white", linewidth=0.4, label=f"Diğer genler (ort={other.mean():.3f})")
        ax.hist(ribo, bins=bins, density=True, alpha=0.65, color=COLORS[org],
                edgecolor="black", linewidth=0.5, label=f"Ribozomal (n={len(ribo)}, ort={ribo.mean():.3f})")
        ax.axvline(other.mean(), color="#4d5656", linestyle="--", linewidth=1.4)
        ax.axvline(ribo.mean(), color=COLORS[org], linestyle="-", linewidth=1.8)
        ax.set_title(f"{org}\n(Mann–Whitney U: {fmt_p(p_map[org])})", fontsize=10.5, fontweight="bold")
        ax.set_xlabel("Kodon Uyum İndeksi (CAI)")
        ax.set_ylabel("Yoğunluk")
        ax.set_xlim(0.0, 1.0)
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8, loc="upper left", frameon=True)

    ax_box = axes2[5]
    y_base = np.arange(len(ORDER))
    offset = 0.18
    other_data = [all_df[(all_df["organizma"] == o) & (~all_df["ribozomal_mi"])]["CAI"].dropna().values for o in ORDER]
    ribo_data = [all_df[(all_df["organizma"] == o) & (all_df["ribozomal_mi"])]["CAI"].dropna().values for o in ORDER]

    bp_other = ax_box.boxplot(other_data, positions=y_base - offset, widths=0.30, vert=False,
                              patch_artist=True, showfliers=False, medianprops=dict(color="black", linewidth=1.4))
    for patch in bp_other["boxes"]:
        patch.set_facecolor("#bdc3c7")
        patch.set_alpha(0.85)

    bp_ribo = ax_box.boxplot(ribo_data, positions=y_base + offset, widths=0.30, vert=False,
                             patch_artist=True, showfliers=False, medianprops=dict(color="black", linewidth=1.4))
    for patch, org in zip(bp_ribo["boxes"], ORDER):
        patch.set_facecolor(COLORS[org])
        patch.set_alpha(0.88)

    ax_box.set_yticks(y_base)
    ax_box.set_yticklabels(ORDER, fontsize=9)
    ax_box.invert_yaxis()
    ax_box.set_xlim(0.0, 1.0)
    ax_box.set_xlabel("Kodon Uyum İndeksi (CAI)")
    ax_box.set_title("5 Organizma CAI Karşılaştırması\n(Gri: Diğer Genler | Renkli: Ribozomal Genler)",
                     fontsize=10.5, fontweight="bold")
    ax_box.grid(axis="x", alpha=0.25)

    fig2.suptitle("Beş Organizmada Kodon Uyum İndeksi (CAI) Dağılımları (Referans: Kendi Ribozomal Genleri)",
                  fontsize=13.5, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.95])
    fig2.savefig(os.path.join(figures_dir, "bes_organizma_cai_dagilimi.png"), dpi=300)
    plt.close(fig2)
    print("Analiz tamamlandi.")


if __name__ == "__main__":
    main()
