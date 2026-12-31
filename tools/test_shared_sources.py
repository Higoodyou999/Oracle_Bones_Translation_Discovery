"""Standard-library regression tests for the reproducible parts of V7.7."""
from copy import deepcopy
import unittest

if __package__:
    from . import shared_sources as ss
else:
    import shared_sources as ss


class Decisions(unittest.TestCase):
    def test_missing_and_zero_are_different(self):
        self.assertEqual(ss.choose([.92, .91, .8], [None, .5, .1]), (0, 0))
        self.assertEqual(ss.choose([.92, .91, .8], [0., .5, .1]), (0, 1))

    def test_uncovered_alternative_cannot_move_up(self):
        self.assertEqual(ss.choose([.74, .73, .70], [-.4, None, .1]), (0, 2))

    def test_prevent_vote_from_removed_alternatives(self):
        self.assertEqual(ss.choose([1, .5, .4], [.3, -.4, .3], [False, True, True]), (1, 2))
        self.assertEqual(ss.choose([1, .5, .4], [.3, -.4, .3], [False, True, False]), (1, 1))

    def test_ties_and_empty_reference_keep_local_result(self):
        self.assertEqual(ss.choose([1., 1.], [-.5, .5]), (0, 0))
        self.assertEqual(ss.choose([1., .88], [-.25, .25]), (0, 0))
        self.assertEqual(ss.choose([.1, .2], [None, None]), (1, 1))
        self.assertEqual(ss.choose([.9], [.1]), (0, 0))

    def test_invalid_inputs(self):
        for args in [([], []), ([1.], []), ([1], [None], [False]),
                     ([1], [0], [1]), ([float("nan")], [0]), ([.2], [float("inf")])]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                ss.choose(*args)


class Publication(unittest.TestCase):
    def test_compact_reconstruction(self):
        r = ss.counts([[0, 1, 4, 0, 2], [1, 0, 0, 3, 3]])
        self.assertEqual(r, dict(first=10, second=11, n=22, gain=3, loss=2, both=8, neither=9))
        self.assertAlmostEqual(ss.delta(r), 1 / 22)

    def test_invalid_rows(self):
        for bad in [[], [[2, 0, 0, 0, 0]], [[0, 0, 0, 0, 1]], [[1, 0, 0, -1, 1]],
                    [[1, 0, 0, 0, 1]] * 2, [[1, 0, True, 0, 1]]]:
            with self.subTest(hist=bad), self.assertRaises(ValueError):
                ss.counts(bad)

    def test_resample_whole_clusters(self):
        blocks = [[0, 1, 0, 1, 1], [1, 0, 1, 0, 1]]
        self.assertEqual(ss.resample(blocks, 500), [-.5, .5])
        self.assertEqual(ss.resample([[3, 3, 1, 0, 40]], 200), [0, 0])

    def test_mutation_breaks_verification(self):
        m, pairs = ss.load()
        for k in ("unsupportedMoves", "available"):
            q = deepcopy(pairs)
            q["policy"]["results"]["hard"][k] += 1
            with self.assertRaises(ValueError):
                ss.check_numbers(m, q)
        p = deepcopy(pairs)
        p["policy"]["prioritize"] = True
        with self.assertRaises(ValueError):
            ss.check_numbers(m, p)

    def test_full_public_result(self):
        ss.verify_files()


if __name__ == "__main__":
    unittest.main()
