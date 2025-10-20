from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, Text, DateTime, ForeignKey, Float, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from typing import Optional
import enum

db = SQLAlchemy()

class FavoriteType(enum.Enum):
    PLANET = "planet"
    CHARACTER = "character"
    VEHICLE = "vehicle"

class User(db.Model):
    __tablename__ = 'user'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(200), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), default=True, nullable=False)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    subscription_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships - Un usuario tiene muchos favoritos
    favorites = relationship("Favorite", back_populates="user", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "username": self.username,
            "subscription_date": self.subscription_date.isoformat() if self.subscription_date else None,
            "is_active": self.is_active
        }

class Planet(db.Model):
    __tablename__ = 'planet'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    climate: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    terrain: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    population: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    diameter: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    gravity: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    orbital_period: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    rotation_period: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    surface_water: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    characters_born_here = relationship("Character", back_populates="homeworld")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "terrain": self.terrain,
            "population": self.population,
            "diameter": self.diameter,
            "gravity": self.gravity,
            "orbital_period": self.orbital_period,
            "rotation_period": self.rotation_period,
            "surface_water": self.surface_water,
            "description": self.description,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

class Character(db.Model):
    __tablename__ = 'character'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    height: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    mass: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    hair_color: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    skin_color: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    eye_color: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    birth_year: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    gender: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    homeworld_id: Mapped[Optional[int]] = mapped_column(ForeignKey('planet.id'), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationships
    homeworld = relationship("Planet", back_populates="characters_born_here")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "height": self.height,
            "mass": self.mass,
            "hair_color": self.hair_color,
            "skin_color": self.skin_color,
            "eye_color": self.eye_color,
            "birth_year": self.birth_year,
            "gender": self.gender,
            "homeworld_id": self.homeworld_id,
            "homeworld": self.homeworld.serialize() if self.homeworld else None,
            "description": self.description,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

class Vehicle(db.Model):
    __tablename__ = 'vehicle'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    model: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    manufacturer: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    cost_in_credits: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    length: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    max_speed: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    crew: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    passengers: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    cargo_capacity: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    vehicle_class: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "model": self.model,
            "manufacturer": self.manufacturer,
            "cost_in_credits": self.cost_in_credits,
            "length": self.length,
            "max_speed": self.max_speed,
            "crew": self.crew,
            "passengers": self.passengers,
            "cargo_capacity": self.cargo_capacity,
            "vehicle_class": self.vehicle_class,
            "description": self.description,
            "image_url": self.image_url,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

class Favorite(db.Model):
    __tablename__ = 'favorite'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    favorite_type: Mapped[str] = mapped_column(SQLEnum(FavoriteType), nullable=False)
    
    # IDs opcionales según el tipo de favorito
    planet_id: Mapped[Optional[int]] = mapped_column(ForeignKey('planet.id'), nullable=True)
    character_id: Mapped[Optional[int]] = mapped_column(ForeignKey('character.id'), nullable=True)
    vehicle_id: Mapped[Optional[int]] = mapped_column(ForeignKey('vehicle.id'), nullable=True)
    
    added_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="favorites")
    planet = relationship("Planet")
    character = relationship("Character")
    vehicle = relationship("Vehicle")

    def serialize(self):
        favorite_data = {
            "id": self.id,
            "user_id": self.user_id,
            "favorite_type": self.favorite_type,
            "added_date": self.added_date.isoformat() if self.added_date else None,
            "notes": self.notes
        }
        
        # Incluir los datos del elemento favorito según el tipo
        if self.favorite_type == FavoriteType.PLANET.value and self.planet:
            favorite_data["planet"] = self.planet.serialize()
        elif self.favorite_type == FavoriteType.CHARACTER.value and self.character:
            favorite_data["character"] = self.character.serialize()
        elif self.favorite_type == FavoriteType.VEHICLE.value and self.vehicle:
            favorite_data["vehicle"] = self.vehicle.serialize()
            
        return favorite_data

## Draw from SQLAlchemy base
try:
    import os
    import sys
    from flask import Flask
    from sqlalchemy.orm import DeclarativeBase
    from sqlalchemy import create_engine
    from eralchemy2 import render_er

    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tmp.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    with app.app_context():
        db.create_all()
        # Generate the diagram
        render_er(db.Model, 'diagram.png')
        print("✅ diagram.png generated successfully!")
        
except Exception as e:
    print("There was a problem generating the diagram:", e)