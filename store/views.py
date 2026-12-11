from django.shortcuts import render
from rest_framework import status
from django.http.response import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product, Category, Check, Cart, CartItem
from .serializer import ProductSerilizer, CategorySerializer, CheckSerializer,  CartItemSerializer


@api_view(["GET"])
def product_get(request, product_id):
    product = Product.objects.get(
                    id=product_id)
    
    result = ProductSerilizer(product)
    
    return JsonResponse(
        data=result.data
    )


@api_view(["POST"])
def product_create(request):
    product_data = ProductSerilizer(data=request.data)

    if product_data.is_valid():
        product_data.save()
        return JsonResponse(data={
            "success":True,
            "error":False,
            "message":"Product is created !"
        })
    else:
        return JsonResponse(data={
            "success":True,
            "error":True,
            "message":product_data.errors
        })
        


@api_view(["GET"])
def products_get_list(request):
    category_id = request.GET.get("category")

    if category_id:
        products = Product.objects.filter(category_id=category_id)
    else:
        products = Product.objects.all()
    
    result = ProductSerilizer(
                        products,  
                        many=True)
    
    return JsonResponse(
        data=result.data, 
        safe=False
        )



@api_view(["DELETE"])
def product_delete(request, product_id):
    try:
        product = Product.objects.get(id = product_id)
        product.delete()
        return JsonResponse(data={
            "success":True,
            "error":False,
            "message":"Product is deleted!"
        })
    except Product.DoesNotExist as error:
        return JsonResponse(data={
            "success":True,
            "error":True,
            "message":"The Product you want to delete is not exist!"
        })


@api_view(["PUT", "PATCH"])
def product_update(request, product_id):
    try:
        product = Product.objects.get(id = product_id)
        update_product = ProductSerilizer(
                        instance=product,
                        data=request.data,
                        partial = True
            )   
        
        if update_product.is_valid():
            update_product.save()
            return JsonResponse(data={
                "success":True,
                "error":False,
                "message":"Product is updated!"
            })
            
    except Product.DoesNotExist as error:
        return JsonResponse(data={
            "success":True,
            "error":True,
            "message":"The Product you want to update is not exist!"
        })
        
        
@api_view(["POST"])
def create_category(request):
    data = CategorySerializer(data=request.data)
    
    if data.is_valid():
        data.save()
        
    return Response(data={"msg":"Success !"}, 
                    status=status.HTTP_201_CREATED)
    
    
@api_view(["GET"])
def get_ctg_list(request):
    ctgs = Category.objects.all()
    
    results = CategorySerializer(ctgs, many=True)
    return JsonResponse(data=results.data, safe=False)


@api_view(["DELETE"])
def delete_ctg(request, ctg_id):
    try:
        ctg = Category.objects.get(id = ctg_id)
        ctg.delete()
        return JsonResponse(data={"message":"Success"})
    except Category.DoesNotExist as error:
        return JsonResponse(data={
            "message":"Category is not found !"})


@api_view(["PATCH", "PUT"])
def category_update(request, ctg_id):
    try:
        ctg = Category.objects.get(id = ctg_id)
        result = CategorySerializer(
                            instance=ctg, 
                            data = request.data,
                            partial = True
                        )
        if result.is_valid():
            result.save()
            
            return JsonResponse(data={
                    "message":"Updated"}
                )
    except Category.DoesNotExist as error:
        return JsonResponse(data={
            "message":"Category is not found !"})
    


@api_view(["GET"])
def product_get_by_barcode(request, barcode):
    try:
        product = Product.objects.get(barcode=barcode)

        result = ProductSerilizer(product)

        return JsonResponse(data=result.data)

    except Product.DoesNotExist:
        return JsonResponse(data={
            "success": False,
            "error": True,
            "message": "Product not found!"
        }, status=404)
    

@api_view(["GET"])
def get_active_check(request):
    check = Check.objects.filter(is_active=True).first()

    if check:
        result = CheckSerializer(check)
        return Response(data=result.data)

    return Response(data={
        "message": "Active check not found!"
    }, status=status.HTTP_404_NOT_FOUND)



@api_view(["POST"])
def add_cart_item(request):
    data = CartItemSerializer(data=request.data)

    if data.is_valid():
        data.save()

        return Response({
            "success": True,
            "message": "Item added to cart!"
        }, status=status.HTTP_201_CREATED)

    return Response({
        "success": False,
        "errors": data.errors
    }, status=status.HTTP_400_BAD_REQUEST)


