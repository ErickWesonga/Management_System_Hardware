from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


MATERIAL_CATALOG = [
    {
        "code": "Cement",
        "name": "Cement",
        "variety": "General purpose - 50 kg bag",
        "unit": "bags",
        "description": "Reliable cement for masonry, foundations, and general construction.",
    },
    {
        "code": "cement_simba_325",
        "name": "Cement",
        "variety": "Simba 32.5N - 50 kg bag",
        "unit": "bags",
        "description": "Reliable cement for masonry, foundations, and general construction.",
    },
    {
        "code": "cement_simba_425",
        "name": "Cement",
        "variety": "Simba 42.5N - 50 kg bag",
        "unit": "bags",
        "description": "Higher-strength cement for structural work and concrete.",
    },
    {
        "code": "cement_tororo_325",
        "name": "Cement",
        "variety": "Tororo 32.5N - 50 kg bag",
        "unit": "bags",
        "description": "Reliable cement for masonry, foundations, and general construction.",
    },
    {
        "code": "cement_hima_325",
        "name": "Cement",
        "variety": "Hima 32.5N - 50 kg bag",
        "unit": "bags",
        "description": "Reliable cement for masonry, foundations, and general construction.",
    },
    {
        "code": "Iron sheets",
        "name": "Iron sheets",
        "variety": "Corrugated - standard",
        "unit": "sheets",
        "description": "Durable roofing sheets available in different profiles and gauges.",
    },
    {
        "code": "sheets_corrugated_28",
        "name": "Iron sheets",
        "variety": "Corrugated - 28 gauge",
        "unit": "sheets",
        "description": "Durable roofing sheets available in different profiles and gauges.",
    },
    {
        "code": "sheets_corrugated_30",
        "name": "Iron sheets",
        "variety": "Corrugated - 30 gauge",
        "unit": "sheets",
        "description": "Durable roofing sheets available in different profiles and gauges.",
    },
    {
        "code": "sheets_box_28",
        "name": "Iron sheets",
        "variety": "Box profile - 28 gauge",
        "unit": "sheets",
        "description": "Durable roofing sheets available in different profiles and gauges.",
    },
    {
        "code": "sheets_box_30",
        "name": "Iron sheets",
        "variety": "Box profile - 30 gauge",
        "unit": "sheets",
        "description": "Durable roofing sheets available in different profiles and gauges.",
    },
    {
        "code": "rebar_8mm",
        "name": "Steel reinforcement bars",
        "variety": "8 mm",
        "unit": "bars",
        "description": "Reinforcement steel for concrete and structural work.",
    },
    {
        "code": "rebar_10mm",
        "name": "Steel reinforcement bars",
        "variety": "10 mm",
        "unit": "bars",
        "description": "Reinforcement steel for concrete and structural work.",
    },
    {
        "code": "rebar_12mm",
        "name": "Steel reinforcement bars",
        "variety": "12 mm",
        "unit": "bars",
        "description": "Reinforcement steel for concrete and structural work.",
    },
    {
        "code": "rebar_16mm",
        "name": "Steel reinforcement bars",
        "variety": "16 mm",
        "unit": "bars",
        "description": "Reinforcement steel for concrete and structural work.",
    },
    {
        "code": "sand_fine",
        "name": "Building sand",
        "variety": "Fine",
        "unit": "loads",
        "description": "Washed sand suitable for plastering and fine finishing.",
    },
    {
        "code": "sand_coarse",
        "name": "Building sand",
        "variety": "Coarse",
        "unit": "loads",
        "description": "Coarse sand for concrete and general construction.",
    },
    {
        "code": "aggregate_half",
        "name": "Stone aggregate",
        "variety": '1/2 inch',
        "unit": "loads",
        "description": "Crushed stone aggregate for concrete and drainage.",
    },
    {
        "code": "aggregate_three_quarter",
        "name": "Stone aggregate",
        "variety": '3/4 inch',
        "unit": "loads",
        "description": "Crushed stone aggregate for concrete and drainage.",
    },
    {
        "code": "block_6inch",
        "name": "Concrete blocks",
        "variety": "6 inch",
        "unit": "blocks",
        "description": "Concrete masonry blocks for walls and partitions.",
    },
    {
        "code": "block_8inch",
        "name": "Concrete blocks",
        "variety": "8 inch",
        "unit": "blocks",
        "description": "Concrete masonry blocks for walls and partitions.",
    },
    {
        "code": "binding_wire",
        "name": "Binding wire",
        "variety": "1 kg coil",
        "unit": "coils",
        "description": "Binding wire for tying reinforcement bars.",
    },
    {
        "code": "roofing_nails_2",
        "name": "Roofing nails",
        "variety": '2 inch',
        "unit": "kg",
        "description": "Galvanized nails for fixing roofing sheets.",
    },
    {
        "code": "roofing_nails_3",
        "name": "Roofing nails",
        "variety": '3 inch',
        "unit": "kg",
        "description": "Galvanized nails for fixing roofing sheets.",
    },
]

# Create your models here.
class Customer(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    material=models.CharField(max_length=100)
    created_at=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    # (args):
        
# contact model
class ContactMessage(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    subject=models.CharField(max_length=100, null=True)
    message=models.TextField()
    created_at=models.DateField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    # (args):


class Order(models.Model):
    STATUS_PENDING = "pending"
    STATUS_CONFIRMED = "confirmed"
    STATUS_COMPLETED = "completed"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="material_orders",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Order #{self.pk} - {self.customer}"


class OrderItem(models.Model):
    MATERIAL_CHOICES = [
        (item["code"], f'{item["name"]} - {item["variety"]}')
        for item in MATERIAL_CATALOG
    ]

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    material = models.CharField(max_length=100, choices=MATERIAL_CHOICES)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    class Meta:
        ordering = ["id"]
        constraints = [
            models.UniqueConstraint(
                fields=["order", "material"],
                name="unique_material_per_order",
            ),
        ]

    def __str__(self):
        return f"{self.quantity} x {self.material}"
        