import argparse

from . import assemblies, blight_response, climate_snps, gblup, resistance_tradeoff

ANALYSES = {"genome-assemblies": assemblies.run, "climate-snps": climate_snps.run,
            "resistance-tradeoff": resistance_tradeoff.run,
            "blight-response": blight_response.run,
            "genomic-prediction": gblup.run}


def main() -> None:
    p = argparse.ArgumentParser(prog="chestnut-analysis")
    p.add_argument("analysis", choices=[*ANALYSES, "all"])
    p.add_argument("--refresh", action="store_true", help="re-download cached inputs")
    args = p.parse_args()
    for name, fn in ANALYSES.items():
        if args.analysis in (name, "all"):
            doc = fn(refresh=args.refresh)
            print(f"{name}: wrote {len(doc['tables'])} tables")
            for f in doc["findings"]:
                print("  -", f)


if __name__ == "__main__":
    main()
