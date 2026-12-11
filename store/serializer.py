from rest_framework import serializers
from .models import Product, Category, Check, CheckItem, Cart, CartItem


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "category_name", "created_at"]
        read_only_fields = ["id", "created_at"]
    
    def validate_category_name(self,category_name):
        print(type(category_name))
        if not isinstance(category_name, str):
            raise serializers.ValidationError(detail="Name need to be string !")
        return category_name
    

class ProductSerilizer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    barcode = serializers.CharField(max_length=100)
    name = serializers.CharField(max_length=100, required=True)
    
    sell_price = serializers.DecimalField(
                            max_digits=10, 
                            decimal_places=2)
    
    original_price = serializers.DecimalField(
                            max_digits=10, 
                            decimal_places=2)
    
    store_amount = serializers.IntegerField()
    
    is_archived = serializers.BooleanField(read_only=True)
    category = CategorySerializer(read_only=True)
    
    def create(self, validated_data):
        return Product.objects.create(**validated_data)
    
    
    def update(self, instance, validated_data):
        # instance.barcode = validated_data.get("bracode", instance.barcode) 
        
        for key , value in validated_data.items():
            setattr(instance, key, value)
            
        instance.save()
         
        return instance
    

class CheckItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CheckItem
        fields = "__all__"


class CheckSerializer(serializers.ModelSerializer):
    items = CheckItemSerializer(many=True, read_only=True)

    class Meta:
        model = Check
        fields = "__all__"



class CartItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = CartItem
        fields = "__all__"
