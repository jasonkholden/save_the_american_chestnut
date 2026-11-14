import gzip

import numpy as np
import pytest

from chestnut_analysis import climate_snps, vcf

HEADER = "##fileformat=VCFv4.3\n#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT"


def write_vcf(path, samples, rows):
    lines = [HEADER + "\t" + "\t".join(samples)]
    for i, gts in enumerate(rows):
        lines.append(f"1\t{100 + i}\tsnp{i}\tA\tT\t.\t.\t.\tGT\t" + "\t".join(gts))
    with gzip.open(path, "wt") as fh:
        fh.write("\n".join(lines) + "\n")
    return path


def test_read_vcf_codes_dosage_and_missing(tmp_path):
    path = write_vcf(tmp_path / "x.vcf.gz", ["a", "b", "c"],
                     [["0/0", "0|1", "1/1"], ["./.", "1/0", "0/0"]])
    variants, d = vcf.read_vcf(path)
    assert variants.POS.tolist() == [100, 101]
    assert d.loc["snp0"].tolist() == [0, 1, 2]
    assert np.isnan(d.loc["snp1", "a"]) and d.loc["snp1", "b"] == 1


def test_standardize_drops_monomorphic_and_centres(tmp_path):
    path = write_vcf(tmp_path / "x.vcf.gz", ["a", "b", "c", "d"],
                     [["0/0", "0/1", "1/1", "0/1"], ["0/0"] * 4])
    _, d = vcf.read_vcf(path)
    z, p = vcf.standardize(d)
    assert z.shape == (4, 1)  # monomorphic SNP removed
    assert p.iloc[0] == pytest.approx(0.5)
    assert z[:, 0].mean() == pytest.approx(0.0)


def test_pca_recovers_two_groups():
    rng = np.random.default_rng(0)
    a = rng.normal(0, 1, (20, 50)) + 3
    b = rng.normal(0, 1, (20, 50)) - 3
    scores, var = vcf.pca(np.vstack([a, b]), n=2)
    assert var[0] > 0.5
    assert (np.sign(scores[:20, 0]) != np.sign(scores[20:, 0])).all()


@pytest.mark.parametrize("name,state,region", [
    ("IYHL_PCRfree_1_NYWAYN01_CCGCGGTT_Castanea_dentata.variant", "NY", "North"),
    ("JAKW_PCRfree_130_NCSWAIN11_CGTTAGAA_Castanea_dentata_I1004_L1.variant2", "NC", "South"),
    ("JCBI_PCRfree_VAMONT02_1_CCGCGGTT_Castanea_dentata_I1028_L1.variant2", "VA", "Central"),
    ("X_PCRfree_1_WTWIND03_AAAA_Castanea_dentata.variant", None, None),
])
def test_parse_sample(name, state, region):
    s = climate_snps.parse_sample(name)
    assert s["state"] == state and s["region"] == region
    assert np.isnan(s["lat"]) == (state is None)
