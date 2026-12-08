# OriginFolio
Administrative evidence tracker for customer-facing origin claims on civilian educational products. It flags missing, expired, or mismatched substantiation before a human reviewer examines an advertisement or label.

## Run
Python 3.10+, standard library.
```sh
python originfolio.py records.json claims.json --as-of 2026-12-08
python -m unittest -v
```
All fixture records are fictional. The tool checks evidence metadata only; it does not assess the underlying documents or determine legal origin, label eligibility, or regulatory certification. Never use its output as approval to publish a claim.

## YC source
Independent administrative software wedge for **Robots Made in America**, Diana Hu, Winter 2027: https://www.ycombinator.com/rfs/ . FTC guidance explains substantiation and careful scoping of origin claims: https://www.ftc.gov/business-guidance/resources/complying-made-usa-standard . This is not affiliated with YC or FTC.

Limited to civilian educational product marketing documentation; no robot engineering, component sourcing, domestic-content calculation, physical specifications, procurement or certification.
