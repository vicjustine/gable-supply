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
