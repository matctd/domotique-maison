import sqlalchemy as sa
from alembic import op

revision = "domotique_0001"
down_revision = None
branch_labels = ("domotique",)
depends_on = None


def upgrade() -> None:
    op.create_table(
        "domotique_devices",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("brand", sa.String(length=50), nullable=False),
        sa.Column("room", sa.String(length=100), nullable=False),
        sa.Column("device_type", sa.String(length=50), nullable=False),
        sa.Column("status", sa.String(length=100), nullable=False),
        sa.Column("temperature_c", sa.Float(), nullable=True),
        sa.Column("humidity_pct", sa.Float(), nullable=True),
        sa.Column("power_w", sa.Float(), nullable=True),
        sa.Column("energy_kwh", sa.Float(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    devices = sa.table(
        "domotique_devices",
        sa.column("name", sa.String),
        sa.column("brand", sa.String),
        sa.column("room", sa.String),
        sa.column("device_type", sa.String),
        sa.column("status", sa.String),
        sa.column("temperature_c", sa.Float),
        sa.column("humidity_pct", sa.Float),
        sa.column("power_w", sa.Float),
        sa.column("energy_kwh", sa.Float),
    )
    op.bulk_insert(
        devices,
        [
            {
                "name": "Thermostat Salon",
                "brand": "Tado",
                "room": "Salon",
                "device_type": "Thermostat",
                "status": "Chauffage actif",
                "temperature_c": 21.5,
                "humidity_pct": 45.0,
                "power_w": None,
                "energy_kwh": None,
            },
            {
                "name": "Thermostat Chambre",
                "brand": "Tado",
                "room": "Chambre",
                "device_type": "Thermostat",
                "status": "En attente",
                "temperature_c": 19.0,
                "humidity_pct": 50.0,
                "power_w": None,
                "energy_kwh": None,
            },
            {
                "name": "Ampoule Cuisine",
                "brand": "IKEA",
                "room": "Cuisine",
                "device_type": "Éclairage",
                "status": "Allumée",
                "temperature_c": None,
                "humidity_pct": None,
                "power_w": 9.5,
                "energy_kwh": 12.4,
            },
            {
                "name": "Prise Bureau",
                "brand": "IKEA",
                "room": "Bureau",
                "device_type": "Prise connectée",
                "status": "En ligne",
                "temperature_c": None,
                "humidity_pct": None,
                "power_w": 42.0,
                "energy_kwh": 8.7,
            },
            {
                "name": "Capteur Cuisine",
                "brand": "Leroy Merlin",
                "room": "Cuisine",
                "device_type": "Capteur",
                "status": "En ligne",
                "temperature_c": 20.8,
                "humidity_pct": 48.0,
                "power_w": None,
                "energy_kwh": None,
            },
            {
                "name": "Module Volets Salon",
                "brand": "Leroy Merlin",
                "room": "Salon",
                "device_type": "Module",
                "status": "Fermé",
                "temperature_c": None,
                "humidity_pct": None,
                "power_w": None,
                "energy_kwh": None,
            },
        ],
    )


def downgrade() -> None:
    op.drop_table("domotique_devices")
