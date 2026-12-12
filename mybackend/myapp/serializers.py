from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.db import transaction
from rest_framework import serializers
from .models import ContactMessage, Customer, Order, OrderItem

User = get_user_model()


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Customer
        fields='__all__'
        
        
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model=ContactMessage
        fields='__all__'
        read_only_fields=['id','created_at']


class RegisterSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate_email(self, email):
        email = email.strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return email

    def validate(self, attrs):
        user = User(username=attrs["email"], email=attrs["email"], first_name=attrs["name"])
        try:
            validate_password(attrs["password"], user=user)
        except ValidationError as error:
            raise serializers.ValidationError({"password": error.messages}) from error
        return attrs


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)


class OrderItemInputSerializer(serializers.Serializer):
    material = serializers.ChoiceField(choices=OrderItem.MATERIAL_CHOICES)
    quantity = serializers.IntegerField(min_value=1)


class OrderItemSerializer(serializers.ModelSerializer):
    material_display = serializers.CharField(source="get_material_display", read_only=True)

    class Meta:
        model = OrderItem
        fields = ["material", "material_display", "quantity"]


class OrderSerializer(serializers.ModelSerializer):
    customer_name = serializers.SerializerMethodField()
    customer_email = serializers.EmailField(source="customer.email", read_only=True)
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ["id", "customer_name", "customer_email", "items", "status", "created_at"]

    def get_customer_name(self, order):
        return order.customer.get_full_name() or order.customer.email


class OrderCreateSerializer(serializers.Serializer):
    items = OrderItemInputSerializer(many=True, allow_empty=False)

    def validate_items(self, items):
        materials = [item["material"] for item in items]
        if len(materials) != len(set(materials)):
            raise serializers.ValidationError("Each material can only appear once per order.")
        return items

    def create(self, validated_data):
        customer = validated_data.pop("customer")
        items = validated_data.pop("items")
        with transaction.atomic():
            order = Order.objects.create(customer=customer)
            OrderItem.objects.bulk_create(
                [OrderItem(order=order, **item) for item in items]
            )
        return order