#!/usr/bin/env python3
"""Compute 300 DPI pixel, point, bleed, and safe-zone sizes for printable kids storybooks."""
import argparse
import json


def calc(trim_w_in, trim_h_in, dpi=300, bleed_in=0.125, safe_in=0.25):
    full_w = trim_w_in + 2 * bleed_in
    full_h = trim_h_in + 2 * bleed_in
    return {
        'trim_inches': [trim_w_in, trim_h_in],
        'trim_points': [round(trim_w_in * 72, 2), round(trim_h_in * 72, 2)],
        'dpi': dpi,
        'trim_pixels': [round(trim_w_in * dpi), round(trim_h_in * dpi)],
        'with_bleed_inches': [round(full_w, 3), round(full_h, 3)],
        'with_bleed_pixels': [round(full_w * dpi), round(full_h * dpi)],
        'safe_live_inches': [round(trim_w_in - 2 * safe_in, 3), round(trim_h_in - 2 * safe_in, 3)],
        'safe_live_pixels': [round((trim_w_in - 2 * safe_in) * dpi), round((trim_h_in - 2 * safe_in) * dpi)],
    }


def main():
    ap = argparse.ArgumentParser(description='Calculate 300 DPI storybook print specs.')
    ap.add_argument('--width', type=float, default=8.5, help='Trim width in inches (TalePie square = 8.5)')
    ap.add_argument('--height', type=float, default=8.5, help='Trim height in inches (TalePie square = 8.5)')
    ap.add_argument('--dpi', type=int, default=300)
    ap.add_argument('--bleed', type=float, default=0.125)
    ap.add_argument('--safe', type=float, default=0.25)
    args = ap.parse_args()
    print(json.dumps(calc(args.width, args.height, args.dpi, args.bleed, args.safe), indent=2))


if __name__ == '__main__':
    main()
