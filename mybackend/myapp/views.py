from django.contrib.auth import authenticate, get_user_model, login, logout
from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from django.views.decorators.http import require_GET
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.decorators import permission_classes
from .models import MATERIAL_CATALOG, ContactMessage, Customer, Order
from .serializers import (
    ContactSerializer,
    CustomerSerializer,
    LoginSerializer,
    OrderCreateSerializer,
    OrderSerializer,
    RegisterSerializer,
)

User = get_user_model()


def serialize_user(user):
    return {
        "id": user.id,
        "name": user.get_full_name() or user.email,
        "email": user.email,
        "is_staff": user.is_staff,
    }


@ensure_csrf_cookie
@require_GET
def csrf_token(request):
    return JsonResponse({"csrfToken": get_token(request)})


@csrf_protect
@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    account = serializer.validated_data
    user = User(
        username=account["email"],
        email=account["email"],
        first_name=account["name"].strip(),
    )
    user.set_password(account["password"])
    user.save()
    login(request, user)
    return Response({"user": serialize_user(user)}, status=status.HTTP_201_CREATED)


@csrf_protect
@api_view(["POST"])
@permission_classes([AllowAny])

def login_customer(request):
    serializer = LoginSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    credentials = serializer.validated_data
    email = credentials["email"].strip().lower()
    user = authenticate(request, username=email, password=credentials["password"])
    if user is None:
        return Response(
            {"detail": "Email or password is incorrect."},
            status=status.HTTP_400_BAD_REQUEST,
        )
    login(request, user)
    return Response({"user": serialize_user(user)})


@api_view(["GET"])
@permission_classes([AllowAny])
def current_user(request):
    if not request.user.is_authenticated:
        return Response({"user": None})
    return Response({"user": serialize_user(request.user)})


@csrf_protect
@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_customer(request):
    logout(request)
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["GET"])
@permission_classes([AllowAny])
def materials_catalog(request):
    return Response(MATERIAL_CATALOG)


@api_view(['GET', 'POST'])
@permission_classes([IsAdminUser])
def customer_list(request):

    # Get all Customers
    if request.method == 'GET':

        Customers = Customer.objects.all()

        serializer = CustomerSerializer(
            Customers,
            many=True
        )

        return Response(serializer.data)

    # Register a new Customer
    elif request.method == 'POST':

        serializer = CustomerSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

# Create your views here.
# @csrf_exempt
@api_view(['GET', 'POST'])
def contact_message(request):
    if request.method == 'GET':
        if not request.user.is_staff:
            return Response(
                {"detail": "You do not have permission to view contact messages."},
                status=status.HTTP_403_FORBIDDEN,
            )
        messages = ContactMessage.objects.all()
        serializer = ContactSerializer(messages, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ContactSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def orders(request):
    if request.method == "GET":
        order_list = Order.objects.select_related("customer").prefetch_related("items")
        if not request.user.is_staff:
            order_list = order_list.filter(customer=request.user)
        return Response(OrderSerializer(order_list, many=True).data)

    serializer = OrderCreateSerializer(data=request.data)
    if serializer.is_valid():
        order = serializer.save(customer=request.user)
        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED,
        )
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
