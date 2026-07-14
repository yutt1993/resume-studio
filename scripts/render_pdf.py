#!/usr/bin/env python3
"""简历 HTML -> PDF 渲染（依赖本机 Chrome + playwright）。
用法: python3 render_pdf.py --in resume.html --out resume.pdf [--paper A4]
"""
import argparse
import os
from playwright.sync_api import sync_playwright


def render(html_path: str, pdf_path: str, paper: str = "A4"):
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page()
        page.goto("file://" + os.path.abspath(html_path), wait_until="networkidle")
        page.pdf(
            path=pdf_path,
            format=paper,
            margin={"top": "8mm", "bottom": "8mm", "left": "8mm", "right": "8mm"},
            print_background=True,
        )
        browser.close()
    print(f"rendered -> {pdf_path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--paper", default="A4")
    args = ap.parse_args()
    render(args.inp, args.out, args.paper)
