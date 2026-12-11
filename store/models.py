from django.db import models



class Category(models.Model):
    category_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)


class Product(models.Model):
    barcode = models.CharField(max_length=100, 
                               unique=True)
    
    name = models.CharField(max_length=100)
    
    sell_price = models.FloatField(default=0.0)
    original_price = models.FloatField(default=0.0)
    store_amount = models.IntegerField(default=0)
    
    is_archived = models.BooleanField(default=False)


    category = models.ForeignKey(Category, 
                            on_delete=models.CASCADE, 
                            related_name="products",
                            blank=True,
                            null=True)
    


class Check(models.Model):
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)




class CheckItem(models.Model):
    check_obj = models.ForeignKey(
        Check,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(default=1)


class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)


class CartItem(models.Model):
    cart = models.ForeignKey(
        Cart,
        on_delete=models.CASCADE,
        related_name="items"
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField(default=1)


