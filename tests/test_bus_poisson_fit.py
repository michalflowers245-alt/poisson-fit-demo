import unittest

import numpy as np

from bus_poisson_fit import TRUE_LAMBDA, mle_lambda


class MleLambdaTests(unittest.TestCase):
    def test_empty_sample_returns_zero(self):
        self.assertEqual(mle_lambda(np.array([], dtype=int)), 0.0)

    def test_estimate_is_the_sample_mean(self):
        self.assertAlmostEqual(mle_lambda(np.array([2, 3, 5], dtype=int)), 10 / 3)

    def test_seeded_simulation_is_reproducible_and_converges(self):
        first = np.random.default_rng(42).poisson(TRUE_LAMBDA, size=20_000)
        second = np.random.default_rng(42).poisson(TRUE_LAMBDA, size=20_000)

        np.testing.assert_array_equal(first, second)
        self.assertTrue(np.issubdtype(first.dtype, np.integer))
        self.assertTrue(np.all(first >= 0))
        self.assertAlmostEqual(mle_lambda(first), TRUE_LAMBDA, delta=0.12)


if __name__ == "__main__":
    unittest.main()
