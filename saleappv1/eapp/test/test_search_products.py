from eapp.dao import load_products
from eapp.test.test_base import test_app, sample_products, test_session


def test_all(sample_products):
    actual_products = load_products()
    assert  len(actual_products) == len(sample_products)

def test_paging(test_app, sample_products):
    actual_products = load_products(page=1)
    assert len(actual_products) == test_app.config["PAGE_SIZE"]
    actual_products = load_products(page=3)
    assert len(actual_products) == 1

def test_km(sample_products):
    actual_products = load_products(kw='iphone')

    assert len(actual_products) == 3
    assert all('iphone' in p.name for p in actual_products )

def test_km_cate(sample_products):
    actual_products = load_products(kw='iphone', cate_id=1)
    assert len(actual_products) == 1
    assert all('iphone' in p.name and p.category_id==1 for p in actual_products)

def test_km_page(sample_products):
    actual_products = load_products(kw='iphone', page=2)
    assert len(actual_products) == 1
    assert actual_products[0].name == 'iphone...def'