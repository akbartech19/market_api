from django.urls import path
from .views import (
    product_get,
    products_get_list,
    product_create,
    product_delete,
    product_update,
    create_category,
    get_ctg_list,
    delete_ctg,
    category_update,
    product_get_by_barcode,
    get_active_check,
    add_cart_item,
)

urlpatterns = [
    path("get-product-list/", 
         products_get_list, 
         name="products_list"
    ),
    path("get-product/<int:product_id>",
         product_get,
         name="product-get"
        ),
    path("create-product",
         product_create,
         name="product-create"
        ),
    
    path("delete-product/<int:product_id>",
         product_delete,
         name="product-delete"
        ),
    
    path("update-product/<int:product_id>",
         product_update,
         name="product-update"
        ),
    
    path("create-category", 
         create_category,
         name="category-create"
        ),
    
    path("get-category-list",
         get_ctg_list,
         name = "ctg-list"
        ),
    
    path("category-delete/<int:ctg_id>",
         delete_ctg,
         name="category_delete"
         ),
    
    path("category-update/<int:ctg_id>",
        category_update,
        name = "ctg_update"
        ),

    path("get-product-by-barcode/<str:barcode>",
        product_get_by_barcode,
        name="product-get-by-barcode"
        ),
    
    path("get-active-check/",
        get_active_check,
        name="active-check"
        ),

    path("cart/add/",
        add_cart_item,
        name="cart-add"
        ),
]
