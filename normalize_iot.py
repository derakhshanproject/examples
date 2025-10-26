import argparse
from pathlib import Path

import pandas as pd

from iot_preprocess import MinMaxNormalizer


def main():
    parser = argparse.ArgumentParser(description="Normalize IoT CSV via Min-Max and save mapping.")
    parser.add_argument("input", type=str, help="Path to input CSV")
    parser.add_argument("output", type=str, help="Path to output normalized CSV")
    parser.add_argument("--columns", nargs="*", default=None, help="Columns to normalize (default: all numeric)")
    parser.add_argument("--mapping", type=str, default=None, help="Optional path to save normalization mapping JSON")
    parser.add_argument("--suffix", type=str, default="_norm", help="Suffix for new columns when not in-place")
    parser.add_argument("--in-place", dest="in_place", action="store_true", help="Normalize columns in place")
    parser.add_argument("--no-in-place", dest="in_place", action="store_false", help="Create new suffixed columns")
    parser.set_defaults(in_place=True)

    args = parser.parse_args()

    inp = Path(args.input)
    out = Path(args.output)
    df = pd.read_csv(inp)

    normalizer = MinMaxNormalizer(columns=args.columns, in_place=args.in_place, suffix=args.suffix)
    normalizer.fit_transform(df)

    out.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out, index=False)

    if args.mapping:
        mp = Path(args.mapping)
        mp.parent.mkdir(parents=True, exist_ok=True)
        normalizer.save(str(mp))


if __name__ == "__main__":
    main()

