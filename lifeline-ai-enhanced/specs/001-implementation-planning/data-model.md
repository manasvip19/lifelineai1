# LifeLine AI - Data Model & Entity Definitions

**Version:** 1.0  
**Date:** May 31, 2026  
**Status:** Ready for Implementation

---

## Entity Relationship Diagram (ERD)

```
┌─────────────────────────────────────────────────────────────────┐
│                    CORE ENTITIES                               │
└─────────────────────────────────────────────────────────────────┘

┌──────────────┐
│   Emergency  │ (SOS Alert from citizen)
├──────────────┤
│ id (PK)      │
│ emergency_id │ (EMR-YYYYMMDD-###)
│ caller_phone │
│ location     │ (Lat/Lng)
│ type         │ (Medical, Accident, Fire, etc)
│ severity     │ (1-10 scale)
│ description  │
│ status       │ (Reported → Dispatch → InTransit → AtHospital → Resolved)
│ created_at   │
│ updated_at   │
└─────────────────┬────────────────────────────────────────┐
                  │                                       │
                  │ assigned_to                    assigned_hospital
                  │                                       │
                  ▼                                       ▼
        ┌──────────────────┐                    ┌──────────────┐
        │    Ambulance     │                    │   Hospital   │
        ├──────────────────┤                    ├──────────────┤
        │ id (PK)          │                    │ id (PK)      │
        │ ambulance_id     │                    │ name         │
        │ location (Lat/Lg)│                    │ address      │
        │ status           │                    │ location     │
        │ driver_name      │                    │ phone        │
        │ driver_phone     │                    │ capacity     │
        │ gps_updated_at   │                    │ available_beds│
        │ last_location    │                    │ services     │
        │ equipment_status │                    │ status       │
        └──────────────────┘                    └──────────────┘
                  │
                  │ follows
                  ▼
        ┌──────────────────┐
        │     Route        │
        ├──────────────────┤
        │ id (PK)          │
        │ ambulance_id (FK)│
        │ from_location    │
        │ to_location      │
        │ distance_km      │
        │ eta_minutes      │
        │ route_points     │ (GeoJSON)
        │ risk_score       │
        │ risk_factors     │
        │ created_at       │
        └──────────────────┘
```

---

## Entity Definitions

### 1. EMERGENCY (Core entity for all incident management)

**Table Name:** `emergencies`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Auto-incrementing database ID |
| `emergency_id` | VARCHAR(50) | UNIQUE, NOT NULL | Human-readable ID (EMR-20260531-001) |
| `caller_phone` | VARCHAR(20) | NOT NULL | Phone number of emergency reporter |
| `caller_name` | VARCHAR(100) | | Name of emergency reporter (optional) |
| `medical_conditions` | TEXT | | Pre-existing conditions (from QR or form) |
| `location_lat` | DECIMAL(10,8) | NOT NULL | Latitude of emergency location |
| `location_lng` | DECIMAL(11,8) | NOT NULL | Longitude of emergency location |
| `location_address` | VARCHAR(255) | | Human-readable address (reverse geocoded) |
| `location_accuracy_m` | INTEGER | | GPS accuracy in meters |
| `emergency_type` | VARCHAR(50) | NOT NULL | Type: Medical, Accident, Fire, Natural Disaster, etc |
| `severity_score` | INTEGER | DEFAULT 5 | Priority score (1-10, where 10 is most critical) |
| `description` | TEXT | | Detailed description of emergency |
| `status` | VARCHAR(50) | DEFAULT 'reported' | Reported → Dispatched → InTransit → AtScene → AtHospital → Resolved |
| `assigned_ambulance_id` | INTEGER | FK | Reference to assigned Ambulance (nullable) |
| `assigned_hospital_id` | INTEGER | FK | Reference to assigned Hospital (nullable) |
| `route_id` | INTEGER | FK | Reference to Route from ambulance to hospital |
| `voice_recorded` | BOOLEAN | DEFAULT false | Whether emergency was reported via voice |
| `voice_transcript` | TEXT | | Transcription of voice call (if applicable) |
| `intake_method` | VARCHAR(20) | | 'voice', 'form', 'api' |
| `created_at` | TIMESTAMP | DEFAULT NOW() | Creation timestamp |
| `updated_at` | TIMESTAMP | DEFAULT NOW() | Last update timestamp |
| `dispatched_at` | TIMESTAMP | | When ambulance was dispatched |
| `at_scene_at` | TIMESTAMP | | When ambulance arrived at scene |
| `in_transit_at` | TIMESTAMP | | When ambulance left scene heading to hospital |
| `admitted_at` | TIMESTAMP | | When patient admitted to hospital |
| `resolved_at` | TIMESTAMP | | When emergency marked resolved |

**Indexes:**
- `INDEX(emergency_id)` - For quick lookup by human-readable ID
- `INDEX(created_at DESC)` - For sorting emergencies by recency
- `INDEX(status)` - For filtering by status
- `INDEX(severity_score DESC)` - For priority queues
- `SPATIAL INDEX(location_lat, location_lng)` - For geographic queries

**Relationships:**
- `assigned_ambulance_id` → `ambulances.id`
- `assigned_hospital_id` → `hospitals.id`
- `route_id` → `routes.id`

---

### 2. AMBULANCE (Fleet management & real-time tracking)

**Table Name:** `ambulances`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `ambulance_id` | VARCHAR(20) | UNIQUE, NOT NULL | Human ID (AMB-001, AMB-002, etc) |
| `registration_number` | VARCHAR(50) | | Vehicle registration plate |
| `location_lat` | DECIMAL(10,8) | | Current latitude (from GPS) |
| `location_lng` | DECIMAL(11,8) | | Current longitude (from GPS) |
| `gps_updated_at` | TIMESTAMP | | When GPS location was last updated |
| `gps_accuracy_m` | INTEGER | | GPS accuracy in meters |
| `status` | VARCHAR(50) | DEFAULT 'available' | Available, Responding, AtScene, InTransit, AtHospital, Maintenance |
| `current_emergency_id` | INTEGER | FK | Currently assigned Emergency (nullable) |
| `driver_name` | VARCHAR(100) | | Name of ambulance driver |
| `driver_phone` | VARCHAR(20) | | Driver phone number (for calling) |
| `driver_license` | VARCHAR(50) | | Driver license number |
| `vehicle_type` | VARCHAR(50) | | Type: Basic, Advanced, Mobile ICU |
| `capacity_beds` | INTEGER | DEFAULT 1 | Number of patient beds |
| `equipment_list` | TEXT | | JSON array of equipment: Oxygen, Stretcher, Defibrillator, etc |
| `equipment_status` | TEXT | | JSON object with status of each equipment |
| `fuel_level_percent` | INTEGER | | Current fuel level (0-100%) |
| `maintenance_due_date` | DATE | | Next scheduled maintenance |
| `is_operational` | BOOLEAN | DEFAULT true | Whether ambulance is available for service |
| `base_station_id` | INTEGER | FK | Associated ambulance station |
| `created_at` | TIMESTAMP | DEFAULT NOW() | |
| `updated_at` | TIMESTAMP | DEFAULT NOW() | |

**Indexes:**
- `INDEX(status)` - For finding available ambulances
- `SPATIAL INDEX(location_lat, location_lng)` - For proximity queries
- `INDEX(current_emergency_id)` - For finding ambulance by emergency
- `INDEX(is_operational)` - For operational vs maintenance filter

---

### 3. HOSPITAL (Capacity monitoring & resource management)

**Table Name:** `hospitals`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `hospital_id` | VARCHAR(50) | UNIQUE, NOT NULL | Human ID (HOSP-001, etc) |
| `name` | VARCHAR(200) | NOT NULL | Hospital name |
| `address` | VARCHAR(255) | | Full address |
| `location_lat` | DECIMAL(10,8) | NOT NULL | Latitude |
| `location_lng` | DECIMAL(11,8) | NOT NULL | Longitude |
| `phone` | VARCHAR(20) | | Hospital main phone |
| `emergency_room_phone` | VARCHAR(20) | | Direct ER phone |
| `capacity_icu_beds` | INTEGER | | Total ICU beds |
| `capacity_general_beds` | INTEGER | | Total general ward beds |
| `capacity_trauma_beds` | INTEGER | | Total trauma beds |
| `available_icu_beds` | INTEGER | | Currently available ICU beds |
| `available_general_beds` | INTEGER | | Currently available general beds |
| `available_trauma_beds` | INTEGER | | Currently available trauma beds |
| `average_wait_time_minutes` | INTEGER | | Avg wait time in ER (updated hourly) |
| `specializations` | TEXT | | JSON array: Cardiology, Trauma, Pediatrics, Neurology, etc |
| `status` | VARCHAR(50) | DEFAULT 'open' | Open, Closed, LimitedServices |
| `is_trauma_center` | BOOLEAN | | Whether it's a designated trauma center |
| `has_icu` | BOOLEAN | | Whether ICU is available |
| `has_emergency_services` | BOOLEAN | DEFAULT true | Whether ER is operational |
| `rating_stars` | DECIMAL(3,2) | | Overall rating (1-5) |
| `last_capacity_update` | TIMESTAMP | | When capacity was last updated |
| `created_at` | TIMESTAMP | | |
| `updated_at` | TIMESTAMP | | |

**Indexes:**
- `INDEX(status)` - For filtering operational hospitals
- `SPATIAL INDEX(location_lat, location_lng)` - For proximity queries
- `INDEX(specializations)` - For specialty matching
- `INDEX(is_trauma_center)` - For trauma-specific searches

---

### 4. ROUTE (Emergency routing & optimization)

**Table Name:** `routes`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `emergency_id` | INTEGER | FK, NOT NULL | Reference to Emergency |
| `ambulance_id` | INTEGER | FK, NOT NULL | Reference to Ambulance |
| `from_location_lat` | DECIMAL(10,8) | NOT NULL | Starting point latitude |
| `from_location_lng` | DECIMAL(11,8) | NOT NULL | Starting point longitude |
| `to_location_lat` | DECIMAL(10,8) | NOT NULL | Destination latitude |
| `to_location_lng` | DECIMAL(11,8) | NOT NULL | Destination longitude |
| `distance_km` | DECIMAL(8,2) | | Total route distance in kilometers |
| `estimated_duration_minutes` | INTEGER | | ETA to destination |
| `actual_duration_minutes` | INTEGER | | Actual duration (filled on completion) |
| `route_geojson` | TEXT | | GeoJSON LineString of route waypoints |
| `route_type` | VARCHAR(50) | DEFAULT 'optimal' | Optimal, Fastest, SafeSt, Alternative1, Alternative2 |
| `traffic_conditions` | VARCHAR(50) | | Clear, Light, Moderate, Heavy, Blocked |
| `hazard_score` | INTEGER | DEFAULT 0 | Risk score (0-100) |
| `hazard_factors` | TEXT | | JSON array of hazards: Flooded, Construction, Accident, etc |
| `alternative_routes` | TEXT | | JSON array of alternative route objects |
| `status` | VARCHAR(50) | DEFAULT 'planned' | Planned, InProgress, Completed |
| `started_at` | TIMESTAMP | | When ambulance started following route |
| `completed_at` | TIMESTAMP | | When route completed |
| `created_at` | TIMESTAMP | DEFAULT NOW() | |
| `updated_at` | TIMESTAMP | DEFAULT NOW() | |

**Indexes:**
- `INDEX(emergency_id)` - For finding route by emergency
- `INDEX(ambulance_id)` - For finding route by ambulance
- `INDEX(status)` - For filtering active vs completed routes

---

### 5. HOSPITAL_UPDATE (Capacity history tracking)

**Table Name:** `hospital_updates`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `hospital_id` | INTEGER | FK, NOT NULL | Reference to Hospital |
| `available_icu_beds` | INTEGER | | ICU beds at this update |
| `available_general_beds` | INTEGER | | General beds at this update |
| `average_wait_time_minutes` | INTEGER | | ER wait time at this update |
| `status` | VARCHAR(50) | | Hospital status at this time |
| `updated_at` | TIMESTAMP | DEFAULT NOW() | When this update occurred |

**Purpose:** Time-series data for tracking hospital capacity over time (for predictions and analytics)

**Indexes:**
- `INDEX(hospital_id, updated_at DESC)` - For historical lookups

---

### 6. PREDICTION (ML model output storage)

**Table Name:** `predictions`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `prediction_type` | VARCHAR(50) | NOT NULL | 'hotspot', 'demand', 'hospital_load' |
| `location_lat` | DECIMAL(10,8) | | Latitude of prediction (nullable for non-spatial) |
| `location_lng` | DECIMAL(11,8) | | Longitude of prediction |
| `prediction_value` | DECIMAL(10,2) | NOT NULL | Predicted value (count, score, percentage) |
| `confidence_score` | DECIMAL(5,4) | | Confidence 0-1 |
| `forecast_window_hours` | INTEGER | | Hours into the future (1, 4, 12, 24) |
| `predicted_at` | TIMESTAMP | NOT NULL | When prediction was generated |
| `actual_value` | DECIMAL(10,2) | | Actual value (filled after window closes) |
| `accuracy_score` | DECIMAL(5,4) | | Accuracy when actual is available |
| `created_at` | TIMESTAMP | DEFAULT NOW() | |

**Purpose:** Store ML model predictions for analytics and validation

---

### 7. RISK_ASSESSMENT (Route risk scoring)

**Table Name:** `risk_assessments`

| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY | Database ID |
| `route_id` | INTEGER | FK | Reference to Route |
| `risk_score` | INTEGER | NOT NULL | Overall risk (0-100) |
| `flood_risk` | BOOLEAN | | Is route in flood zone? |
| `construction_risk` | BOOLEAN | | Is route under construction? |
| `accident_history_score` | INTEGER | | Historical accident frequency |
| `traffic_congestion_score` | INTEGER | | Current traffic congestion level |
| `visibility_score` | INTEGER | | Weather-based visibility (0-100) |
| `alternative_available` | BOOLEAN | | Are safer alternatives available? |
| `recommendation` | TEXT | | Human-readable recommendation |
| `created_at` | TIMESTAMP | DEFAULT NOW() | |

---

## Validation Rules

### Emergency Entity Validation

- `emergency_id`: Format EMR-YYYYMMDD-###
- `location_lat`: Valid latitude (-90 to +90)
- `location_lng`: Valid longitude (-180 to +180)
- `emergency_type`: Must be in defined set (Medical, Accident, Fire, etc)
- `severity_score`: Integer 1-10
- `status`: Must be valid state (Reported, Dispatched, etc)
- `phone`: Valid phone format

### Ambulance Entity Validation

- `location_lat/lng`: Must be within service area
- `status`: Must be valid state (Available, Responding, etc)
- `gps_updated_at`: Must be recent (< 5 minutes for operational status)
- `fuel_level_percent`: 0-100
- `capacity_beds`: > 0

### Hospital Entity Validation

- `available_beds`: 0 ≤ available ≤ capacity
- `location_lat/lng`: Must be valid
- `specializations`: Must be from defined list
- `rating_stars`: 0-5.0

---

## State Transitions

### Emergency Status Flow

```
Reported
   ↓
Dispatched (ambulance assigned)
   ↓
InTransit (ambulance en route)
   ↓
AtScene (ambulance at location)
   ↓
AtHospital (patient admitted)
   ↓
Resolved (emergency complete)
   
Possible transitions:
- From any state → Cancelled (if emergency becomes invalid)
- From Dispatched → Dispatched (if reassigning ambulance)
- From AtScene → AtScene (if reassigning hospital)
```

### Ambulance Status Flow

```
Available (ready for dispatch)
   ↓
Responding (dispatched to emergency)
   ↓
AtScene (at emergency location)
   ↓
InTransit (en route to hospital)
   ↓
AtHospital (dropped patient, waiting)
   ↓
Available (back on duty)

Side states:
- Maintenance (not available)
- Offline (GPS not updating)
```

---

## Relationships Summary

| From | To | Type | Cardinality | Description |
|------|----|----|-------------|-------------|
| Emergency | Ambulance | assigned_to | Many-to-One | One emergency assigned to one ambulance |
| Emergency | Hospital | assigned_to | Many-to-One | One emergency assigned to one hospital |
| Emergency | Route | has | One-to-One | Each emergency has a route to hospital |
| Ambulance | Route | follows | One-to-Many | Ambulance can have multiple completed routes |
| Hospital | Hospital_Update | has | One-to-Many | Hospital capacity history |
| Route | Risk_Assessment | has | One-to-One | Each route has risk assessment |

---

## Indexes for Performance

**Critical Indexes (query optimization):**
1. `emergencies(status, severity_score DESC, created_at DESC)` - Dashboard filtering
2. `ambulances(location_lat, location_lng, is_operational)` - Proximity + availability
3. `hospitals(location_lat, location_lng, status)` - Hospital discovery
4. `routes(emergency_id, status)` - Route tracking
5. `hospital_updates(hospital_id, updated_at DESC)` - Capacity trends

**Full-Text Search (if enabled):**
- `emergencies.description` - Search emergency descriptions
- `hospitals.name` - Search hospital names
- `hospitals.specializations` - Search specialties

---

## Data Integrity Constraints

- **Referential Integrity:** Foreign keys enforced at database level
- **Temporal Constraints:** `updated_at >= created_at` always true
- **Logical Constraints:** 
  - Emergency status follows defined transitions
  - Ambulance can only be assigned to one active emergency
  - Hospital available beds ≤ total capacity
- **Uniqueness:** `emergency_id`, `ambulance_id`, `hospital_id` are unique

---

**Data Model Version:** 1.0  
**Status:** Ready for Database Implementation
