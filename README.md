# Wi-Fi Router's One-Line Excuse

A make.fun entry for *"The Funniest One-Line Excuse Your Wi-Fi Router Gave
for Dropping Your Call."*

The entry is a single deadpan line spoken in the first person by the router,
dodging the usual microwave, smart-fridge, and "circle back" clichés in favor
of cold corporate legalese:

> Per my Terms of Service, section 3.2, I may drop your call at any time,
> for any reason, or for no reason at all.

## Files

- `main.py` — writes the line to `entry.txt`.
- `output/entry.txt` — the delivered one-line entry (no trailing newline).

## Run

```sh
python3 main.py
```

The line is written to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is
set, otherwise to `/output/entry.txt`. Pure Python 3 stdlib; deterministic,
no randomness, no network.
