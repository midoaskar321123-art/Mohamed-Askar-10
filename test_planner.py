import random
import unittest

from course_planner import CycleError, read_courses, semesters, topological_order


def respects(graph, position):
    return all(position[u] < position[v] for u in graph for v in graph[u])


class PlannerTests(unittest.TestCase):
    def test_lecture_example(self):
        g = read_courses("Prog101 -> DataStruct -> Algo\nMath101 -> Math201 -> Algo")
        self.assertTrue(respects(g, {u: i for i, u in enumerate(topological_order(g))}))

    def test_cycle_is_reported(self):
        with self.assertRaises(CycleError) as ctx:
            topological_order(read_courses("a -> b -> c -> a"))
        self.assertEqual(ctx.exception.cycle, ["a", "b", "c", "a"])

    def test_self_prerequisite(self):
        with self.assertRaises(CycleError):
            semesters(read_courses("a -> a"))

    def test_random_dags(self):
        for seed in range(200):
            rng = random.Random(seed)
            g = {str(i): [str(j) for j in range(i + 1, 10) if rng.random() < 0.2]
                 for i in range(10)}
            plan = semesters(g, 3)
            term = {u: i for i, t in enumerate(plan) for u in t}
            self.assertEqual(sorted(term), sorted(g))
            self.assertTrue(all(len(t) <= 3 for t in plan))
            self.assertTrue(respects(g, term))


if __name__ == "__main__":
    unittest.main()
