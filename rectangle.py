def area(a,b):
    return a*b
def perimeter(a,b):
    return 2*(a+b)

import unittest


class RectangleTestCase(unittest.TestCase):
    
    # Тесты для функции площади
    def test_zero_area(self):
        """Площадь при нулевой стороне"""
        res = area(10, 0)
        self.assertEqual(res, 0)
    
    def test_square_area(self):
        """Площадь квадрата"""
        res = area(10, 10)
        self.assertEqual(res, 100)
    
    def test_normal_area(self):
        """Площадь обычного прямоугольника"""
        res = area(5, 8)
        self.assertEqual(res, 45)
    
    def test_large_numbers_area(self):
        """Площадь с большими числами"""
        res = area(100, 50)
        self.assertEqual(res, 5000)
    
    def test_float_area(self):
        """Площадь с дробными числами"""
        res = area(3.5, 2)
        self.assertEqual(res, 7.0)
    
    # Тесты для функции периметра
    def test_zero_perimeter(self):
        """Периметр при нулевой стороне"""
        res = perimeter(10, 0)
        self.assertEqual(res, 20)
    
    def test_square_perimeter(self):
        """Периметр квадрата"""
        res = perimeter(10, 10)
        self.assertEqual(res, 40)
    
    def test_normal_perimeter(self):
        """Периметр обычного прямоугольника"""
        res = perimeter(5, 8)
        self.assertEqual(res, 26)
    
    def test_large_numbers_perimeter(self):
        """Периметр с большими числами"""
        res = perimeter(100, 50)
        self.assertEqual(res, 300)
    
    def test_float_perimeter(self):
        """Периметр с дробными числами"""
        res = perimeter(3.5, 2)
        self.assertEqual(res, 11.0)


