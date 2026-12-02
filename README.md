# gable-supply

Freight quoting for the Gable carrier network.

`gable.freight` turns a carrier name and a parcel weight into a quote.
Rates are whole cents throughout; the formatting layer is the only place
that divides by 100.

## Running the tests

```
pip install -r requirements.txt
python -m pytest
```

## Dependencies

Direct dependencies are pinned in `requirements.txt`. The pins are
deliberate: this service quotes money, and a surprise minor-version
bump in a transport library has broken rounding here before.

Nothing currently checks what a pull request does to that dependency
set, and nothing publishes an inventory of what actually ships.

## Supply chain 

`.github/workflows/supply.yml` carries tow jobs on one workflow, each goated to a different event: 

|  Job  | Event | What it does |
| --- | --- | --- | 
| `review ` | `pull_request ` | Diffs the dependency set and fails the check if the changes introduce vulnerable dependencies. |
| `sbom` | `push to `main`    | Generate an SPDX bill of materia from the source, renders a summary and uploads it as an artifact. |

The job never run togther. A pull request **changed**. An existing advisory on an untouched pin is Depandabot's concern, not this gate's. 
