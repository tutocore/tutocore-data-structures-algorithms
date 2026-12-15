import unittest
from algorithms import binary_search, insertion_sort, bfs, balanced_brackets
class Algorithms(unittest.TestCase):
    def test_search(self):
        self.assertEqual(binary_search([1,3,5],3),1)
        self.assertEqual(binary_search([],4),-1)
        self.assertEqual(binary_search([1,3],2),-1)
    def test_sort(self):
        original = [3,1,2,1]
        self.assertEqual(insertion_sort(original),[1,1,2,3])
        self.assertEqual(original,[3,1,2,1])
        self.assertEqual(insertion_sort([]),[])
    def test_bfs(self):
        self.assertEqual(bfs({'A':['B','C'],'B':['A','D'],'C':['D']},'A'),['A','B','C','D'])
    def test_brackets(self):
        self.assertTrue(balanced_brackets('({[]})'))
        self.assertFalse(balanced_brackets('([)]'))
        self.assertFalse(balanced_brackets('('))
        self.assertTrue(balanced_brackets(''))
