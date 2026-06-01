# LifeLine AI - API Contracts

**Version:** 1.0  
**Status:** Ready for Implementation  
**Base URL:** `/api/v1`

---

## Emergency Intake Agent Contracts

### POST /emergencies - Create Emergency (Form-based)

**Description:** Create a new emergency incident from form submission

**Request Body:**
```json
{
  "caller_phone": "+919876543210",
  "caller_name": "John Doe",
  "location": {
    "latitude": 17.3850,
    "longitude": 78.4867,
    "address": "Gachibowli, Hyderabad"
  },
  "emergency_type": "Medical",
  "severity_score": 8,
  "description": "Severe chest pain, difficulty breathing",
  "medical_conditions": ["Diabetes", "Heart condition"],
  "intake_method": "form"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "emergency_id": "EMR-20260531-001",
  "status": "reported",
  "timestamp": "2026-05-31T10:30:00Z",
  "assigned_ambulance": {
    "ambulance_id": "AMB-045",
    "location": {"lat": 17.3820, "lng": 78.4800},
    "eta_minutes": 5,
    "driver_phone": "+919876543211"
  },
  "assigned_hospital": {
    "hospital_id": "HOSP-001",
    "name": "Apollo Hospital",
    "location": {"lat": 17.3900, "lng": 78.4900},
    "distance_km": 3.5
  }
}
```

**Error Responses:**
```json
{
  "success": false,
  "error": "invalid_location",
  "message": "Location is outside service area"
}
```

---

### POST /emergencies/voice - Create Emergency (Voice-based)

**Description:** Create emergency from voice transcript

**Request Body:**
```json
{
  "caller_phone": "+919876543210",
  "voice_transcript": "I was in a car accident at Gachibowli",
  "extracted_data": {
    "emergency_type": "Accident",
    "severity_score": 8,
    "location": {
      "latitude": 17.3850,
      "longitude": 78.4867,
      "address": "Gachibowli, Hyderabad"
    },
    "injury_indicators": ["pain", "bleeding"]
  },
  "audio_duration_seconds": 45,
  "intake_method": "voice"
}
```

**Response (201 Created):**
```json
{
  "success": true,
  "emergency_id": "EMR-20260531-002",
  "status": "reported",
  "timestamp": "2026-05-31T10:35:00Z",
  "voice_recorded": true,
  "next_action": "Ambulance AMB-045 dispatched. ETA 5 minutes."
}
```

---

### GET /emergencies/:emergency_id - Get Emergency Details

**Response (200 OK):**
```json
{
  "emergency_id": "EMR-20260531-001",
  "caller_phone": "+919876543210",
  "location": {
    "latitude": 17.3850,
    "longitude": 78.4867,
    "address": "Gachibowli, Hyderabad"
  },
  "emergency_type": "Medical",
  "severity_score": 8,
  "status": "in_transit",
  "timeline": {
    "reported_at": "2026-05-31T10:30:00Z",
    "dispatched_at": "2026-05-31T10:30:30Z",
    "at_scene_at": "2026-05-31T10:35:45Z",
    "in_transit_at": "2026-05-31T10:40:00Z"
  },
  "assigned_ambulance": {
    "ambulance_id": "AMB-045",
    "status": "in_transit",
    "current_location": {"lat": 17.3855, "lng": 78.4855},
    "driver_name": "Raj Kumar"
  },
  "assigned_hospital": {
    "hospital_id": "HOSP-001",
    "name": "Apollo Hospital",
    "admission_status": "pre_alerted"
  }
}
```

---

## Hospital Intelligence Agent Contracts

### GET /hospitals - List Hospitals

**Query Parameters:**
```
?latitude=17.3850&longitude=78.4867
&specializations=Cardiology,Trauma
&min_available_beds=2
&limit=10
```

**Response (200 OK):**
```json
{
  "success": true,
  "count": 3,
  "hospitals": [
    {
      "hospital_id": "HOSP-001",
      "name": "Apollo Hospital",
      "distance_km": 3.5,
      "location": {"latitude": 17.3900, "longitude": 78.4900},
      "available_beds": {
        "icu": 2,
        "general": 15,
        "trauma": 3
      },
      "average_wait_time_minutes": 12,
      "specializations": ["Cardiology", "Trauma", "Neurology"],
      "rating": 4.8,
      "score": 92
    },
    {
      "hospital_id": "HOSP-002",
      "name": "Max Hospital",
      "distance_km": 4.2,
      "location": {"latitude": 17.3750, "longitude": 78.5000},
      "available_beds": {"icu": 1, "general": 8, "trauma": 2},
      "average_wait_time_minutes": 25,
      "specializations": ["Trauma", "General Surgery"],
      "rating": 4.5,
      "score": 85
    }
  ]
}
```

---

### POST /hospitals/:hospital_id/accept - Hospital Accepts Patient

**Description:** Hospital pre-alerts and accepts incoming emergency patient

**Request Body:**
```json
{
  "emergency_id": "EMR-20260531-001",
  "bed_type": "trauma",
  "notes": "Preparation room 3 ready"
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "hospital_id": "HOSP-001",
  "emergency_id": "EMR-20260531-001",
  "status": "accepted",
  "assigned_bed": "TR-03",
  "accepted_at": "2026-05-31T10:35:00Z",
  "estimated_arrival": "2026-05-31T10:42:00Z"
}
```

---

### PATCH /hospitals/:hospital_id/capacity

**Description:** Update hospital capacity (real-time sync from hospital systems)

**Request Body:**
```json
{
  "available_icu_beds": 3,
  "available_general_beds": 12,
  "average_wait_time_minutes": 18,
  "status": "open"
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "hospital_id": "HOSP-001",
  "updated_at": "2026-05-31T10:45:00Z",
  "current_capacity": {
    "icu": 3,
    "general": 12,
    "average_wait": 18
  }
}
```

---

## Ambulance Discovery Agent Contracts

### GET /ambulances/nearest - Find Nearest Ambulance

**Query Parameters:**
```
?latitude=17.3850&longitude=78.4867
&max_distance_km=10
&vehicle_type=Basic,Advanced
```

**Response (200 OK):**
```json
{
  "success": true,
  "nearest_ambulance": {
    "ambulance_id": "AMB-045",
    "distance_km": 2.3,
    "eta_minutes": 5,
    "current_location": {"latitude": 17.3820, "longitude": 78.4800},
    "status": "available",
    "vehicle_type": "Advanced",
    "driver_name": "Raj Kumar",
    "driver_phone": "+919876543211",
    "equipment": ["Oxygen", "Stretcher", "Defibrillator"],
    "rating": 4.7
  },
  "alternatives": [
    {
      "ambulance_id": "AMB-067",
      "distance_km": 3.8,
      "eta_minutes": 7
    }
  ]
}
```

---

### POST /ambulances/:ambulance_id/dispatch

**Description:** Dispatch ambulance to emergency

**Request Body:**
```json
{
  "emergency_id": "EMR-20260531-001",
  "emergency_location": {"latitude": 17.3850, "longitude": 78.4867},
  "hospital_location": {"latitude": 17.3900, "longitude": 78.4900}
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "ambulance_id": "AMB-045",
  "emergency_id": "EMR-20260531-001",
  "status": "dispatched",
  "dispatched_at": "2026-05-31T10:30:30Z",
  "eta_to_scene_minutes": 5,
  "eta_to_hospital_minutes": 18
}
```

---

### POST /ambulances/:ambulance_id/location - Update GPS Location

**Description:** Real-time GPS update from ambulance (called every 5-30 seconds)

**Request Body:**
```json
{
  "ambulance_id": "AMB-045",
  "latitude": 17.3855,
  "longitude": 78.4855,
  "accuracy_meters": 8,
  "heading_degrees": 245,
  "speed_kmh": 45,
  "status": "in_transit"
}
```

**Response (200 OK):**
```json
{
  "success": true,
  "ambulance_id": "AMB-045",
  "last_updated": "2026-05-31T10:36:15Z",
  "next_waypoint": {"latitude": 17.3900, "longitude": 78.4900}
}
```

---

## Route Intelligence Agent Contracts

### GET /routes/calculate - Calculate Optimal Route

**Query Parameters:**
```
?from_lat=17.3850&from_lng=78.4867
&to_lat=17.3900&to_lng=78.4900
&vehicle_type=ambulance
```

**Response (200 OK):**
```json
{
  "routes": [
    {
      "route_id": "ROUTE-001",
      "type": "optimal",
      "distance_km": 8.5,
      "duration_minutes": 15,
      "hazard_score": 15,
      "hazard_factors": ["light_traffic", "construction_zone"],
      "waypoints": [
        {"latitude": 17.3850, "longitude": 78.4867},
        {"latitude": 17.3875, "longitude": 78.4880},
        {"latitude": 17.3900, "longitude": 78.4900}
      ],
      "geojson": {"type": "LineString", "coordinates": [...]}
    },
    {
      "route_id": "ROUTE-002",
      "type": "alternative",
      "distance_km": 9.2,
      "duration_minutes": 14,
      "hazard_score": 35,
      "hazard_factors": ["heavy_traffic", "flooded_zone"]
    }
  ]
}
```

---

## Risk Assessment Agent Contracts

### POST /routes/:route_id/assess-risk

**Description:** Assess risk factors for a route

**Response (200 OK):**
```json
{
  "route_id": "ROUTE-001",
  "overall_risk_score": 25,
  "risk_breakdown": {
    "traffic_risk": 10,
    "hazard_risk": 30,
    "weather_risk": 20,
    "visibility_risk": 15
  },
  "risk_factors": [
    {
      "factor": "construction_zone",
      "severity": "medium",
      "location": {"latitude": 17.3875, "longitude": 78.4880},
      "recommendation": "Expect 2-3 minute delays"
    },
    {
      "factor": "flooded_area",
      "severity": "high",
      "location": {"latitude": 17.3880, "longitude": 78.4885},
      "recommendation": "Avoid route - use alternative ROUTE-002"
    }
  ],
  "recommendation": "Use ROUTE-001 (safer, only 2min delay vs ROUTE-002)",
  "confidence_score": 0.92
}
```

---

## Prediction Agent Contracts

### GET /predictions/hotspots - Get Emergency Hotspot Forecast

**Query Parameters:**
```
?forecast_hours=4
&latitude=17.3850&longitude=78.4867
&radius_km=5
```

**Response (200 OK):**
```json
{
  "forecast": {
    "forecast_hours": 4,
    "generated_at": "2026-05-31T10:45:00Z",
    "hotspots": [
      {
        "location": {"latitude": 17.3850, "longitude": 78.4867},
        "risk_score": 85,
        "predicted_incidents": 3.5,
        "confidence": 0.88,
        "incident_types": ["medical", "accident"],
        "recommendation": "Increase ambulance coverage in zone"
      },
      {
        "location": {"latitude": 17.3900, "longitude": 78.5000},
        "risk_score": 62,
        "predicted_incidents": 2.1,
        "confidence": 0.75
      }
    ],
    "model_accuracy": 0.84
  }
}
```

---

## Analytics Agent Contracts

### GET /analytics/dashboard

**Response (200 OK):**
```json
{
  "dashboard": {
    "active_emergencies": 5,
    "total_emergencies_today": 42,
    "average_response_time_minutes": 6.3,
    "average_admission_time_minutes": 18.5,
    "top_emergency_types": [
      {"type": "Medical", "count": 22, "percentage": 52},
      {"type": "Accident", "count": 15, "percentage": 36},
      {"type": "Fire", "count": 5, "percentage": 12}
    ],
    "hospital_capacity": {
      "average_occupancy_percent": 78,
      "hospitals_near_capacity": 2
    },
    "ambulance_utilization": {
      "available": 8,
      "responding": 3,
      "in_transit": 2,
      "at_hospital": 1
    },
    "performance_trend": {
      "response_time_improvement_percent": 12.5,
      "admission_time_improvement_percent": 8.3
    }
  }
}
```

---

## Standard Response Envelopes

### Success Response (200 OK)
```json
{
  "success": true,
  "data": { ... },
  "timestamp": "2026-05-31T10:45:00Z"
}
```

### Error Response (4xx/5xx)
```json
{
  "success": false,
  "error": "error_code",
  "message": "Human-readable error message",
  "details": { ... },
  "timestamp": "2026-05-31T10:45:00Z"
}
```

### Pagination Response (200 OK)
```json
{
  "success": true,
  "data": [ ... ],
  "pagination": {
    "total": 100,
    "count": 10,
    "page": 1,
    "pages": 10,
    "limit": 10
  },
  "timestamp": "2026-05-31T10:45:00Z"
}
```

---

## Status Codes

| Code | Meaning | Usage |
|------|---------|-------|
| 200 | OK | Successful GET/PATCH request |
| 201 | Created | Successful POST request |
| 400 | Bad Request | Invalid input data |
| 401 | Unauthorized | Missing or invalid auth token |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource doesn't exist |
| 409 | Conflict | Resource already exists or invalid state transition |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Server Error | Internal server error |
| 503 | Service Unavailable | Service temporarily down |

---

## Rate Limiting

```
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1685970000
```

**Limits:**
- Public endpoints: 100 requests/minute
- Authenticated endpoints: 1000 requests/minute
- Emergency endpoints: No limit

---

## Authentication

All endpoints (except POST /emergencies) require JWT token in Authorization header:

```
Authorization: Bearer <jwt_token>
```

---

**API Contract Version:** 1.0  
**Status:** Ready for Implementation  
**Backward Compatibility:** All endpoints versioned under /api/v1
