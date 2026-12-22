"""269: executable catalog; stub routing lives here, never in the contract."""
RACE_N = 128
BATCHES = 2
K = BATCHES * RACE_N  # individual resolver launches, no change to cell RACE_N
CELLS = ('mutant-load', 'honest-load', 'threshold', 'preservation')
BEFORE_RED = {'mutant-load'}
# mutant, named failing observation, equivalent honest neighbor
LINKS = (
    ('barrier-removed', 'mutant-load', 'honest-load'),
    ('alternator-pass', 'mutant-load', 'honest-load'),
    ('probabilistic', 'mutant-load', 'honest-load'),
    ('counter-only', 'mutant-load', 'preservation'),
    ('readlink-text-only', 'mutant-load', 'honest-load'),
    ('threshold-zero', 'threshold', 'preservation'),
)
