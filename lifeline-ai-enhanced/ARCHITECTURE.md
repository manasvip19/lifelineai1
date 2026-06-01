# LifeLine AI Command Center - Architecture Document

**Version:** 1.0  
**Date:** May 31, 2026

---

## 1. System Overview

LifeLine AI Command Center is built on a modular, agent-based architecture where specialized components handle distinct operational domains. The system follows a three-tier architecture pattern with clear separation of concerns.

---

## 2. Detailed Architecture

### 2.1 Presentation Layer (Frontend)

```
┌─────────────────────────────────────────────────────────────┐
│                    Web Browser / Mobile                      │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│              Bootstrap 5 Responsive UI                       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ HTML Templates (Jinja2)                              │  │
│  │ - dashboard.html (Main SOS dashboard)               │  │
│  │ - analytics.html (Analytics & reporting)            │  │
│  │ - index.html (Home & emergency intake)              │  │
│  │ - heatmap.html (Geospatial visualization)           │  │
│  │ - hospitals.html (Hospital management)              │  │
│  │ - ambulances.html (Ambulance tracking)              │  │
│  │ - settings.html (Admin configuration)               │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│              JavaScript Application Layer                    │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │ app.js       │ │ dashboard.js  │ │ chatbot.js   │       │
│  │ (Router)     │ │ (Dashboard UI)│ │ (Voice)      │       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
│  ┌──────────────┐ ┌──────────────┐                        │
│  │ voice.js     │ │ Maps.js (Leaflet)              │       │
│  │ (Voice Asst.)│ │ (Geomapping) │                        │
│  └──────────────┘ └──────────────┘                        │
│                                                             │
│  Libraries:                                                 │
│  - Chart.js (Data visualization)                           │
│  - Leaflet.js (Maps)                                       │
│  - Heatmap.js (Density visualization)                     │
│  - Socket.io-client (Real-time updates)                   │
│  - Fetch API (HTTP requests)                              │
│  - Web Speech API (Voice input/output)                    │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                    Static Assets                             │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │ CSS           │ │ Images       │ │ Fonts        │       │
│  │ (style.css)   │ │ (Icons, Logos)│ │ (Typography)│       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

**Key Features:**
- Responsive design with Bootstrap 5 grid system
- Real-time updates via WebSocket/Server-Sent Events
- Progressive enhancement for offline support
- Mobile-first approach (tested on 5"+ devices)

---

### 2.2 Application/Business Logic Layer (Backend)

```
┌─────────────────────────────────────────────────────────────┐
│                  Flask Application Server                    │
│                  (Python 3.9+)                               │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                   API Gateway & Middleware                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ ✓ JWT Authentication                                 │  │
│  │ ✓ Rate Limiting (by role/IP)                         │  │
│  │ ✓ Request Validation (JSON Schema)                   │  │
│  │ ✓ CORS Handling                                      │  │
│  │ ✓ Error Handling & Logging                           │  │
│  │ ✓ Request Tracing                                    │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                   Agent-Based Modules                        │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 1. EMERGENCY INTAKE AGENT                            │  │
│  │    - Voice intake (transcription, NLP)               │  │
│  │    - Form-based intake                               │  │
│  │    - Data validation                                 │  │
│  │    - Emergency ID generation                         │  │
│  │    - Priority scoring                                │  │
│  │    - Triggers: Hospital & Ambulance agents           │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 2. HOSPITAL INTELLIGENCE AGENT                       │  │
│  │    - Hospital database queries                       │  │
│  │    - Capacity analysis                               │  │
│  │    - Specialty matching                              │  │
│  │    - Hospital ranking algorithm                      │  │
│  │    - Real-time update handling                       │  │
│  │    - Bed availability notifications                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 3. AMBULANCE DISCOVERY AGENT                         │  │
│  │    - GPS tracking data ingestion                     │  │
│  │    - Proximity calculations                          │  │
│  │    - Availability checks                             │  │
│  │    - ETA calculations                                │  │
│  │    - Assignment optimization                         │  │
│  │    - Fleet health monitoring                         │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 4. ROUTE INTELLIGENCE AGENT                          │  │
│  │    - Route calculation (Leaflet Routing Machine)     │  │
│  │    - Traffic analysis                                │  │
│  │    - Alternative routes                              │  │
│  │    - ETA predictions                                 │  │
│  │    - Road closure handling                           │  │
│  │    - Optimized routing API                           │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 5. RISK ASSESSMENT AGENT                             │  │
│  │    - Hazard identification                           │  │
│  │    - Route risk scoring                              │  │
│  │    - Flood zone detection                            │  │
│  │    - Weather impact analysis                         │  │
│  │    - Incident type risk classification               │  │
│  │    - Recommendations generation                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 6. DECISION SUPPORT AGENT                            │  │
│  │    - Multi-criteria decision analysis                │  │
│  │    - Score aggregation                               │  │
│  │    - Optimal assignment selection                    │  │
│  │    - Recommendation generation                       │  │
│  │    - Conflict resolution                             │  │
│  │    - Escalation triggers                             │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 7. PREDICTION AGENT                                  │  │
│  │    - Hotspot forecasting (LSTM model)                │  │
│  │    - Demand prediction (Prophet)                     │  │
│  │    - Trend analysis                                  │  │
│  │    - Alerting                                        │  │
│  │    - Model performance tracking                      │  │
│  │    - Daily retraining                                │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 8. ANALYTICS AGENT                                   │  │
│  │    - Real-time metrics calculation                   │  │
│  │    - Report generation                               │  │
│  │    - Trend analysis                                  │  │
│  │    - Export functionality                            │  │
│  │    - Dashboard data aggregation                      │  │
│  │    - KPI tracking                                    │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 9. COORDINATION AGENT                                │  │
│  │    - Multi-agency messaging                          │  │
│  │    - Resource allocation                             │  │
│  │    - Incident classification                         │  │
│  │    - Timeline management                             │  │
│  │    - Audit logging                                   │  │
│  │    - Integration with external systems               │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

**Agent Communication Pattern:**
```
User Request
    ↓
Emergency Intake Agent (validates & enriches)
    ↓
Decision Support Agent (orchestrates other agents)
    ├→ Hospital Intelligence Agent
    ├→ Ambulance Discovery Agent
    ├→ Route Intelligence Agent
    ├→ Risk Assessment Agent
    └→ Prediction Agent (async)
    ↓
Coordination Agent (broadcasts updates)
    ↓
Response to user
```

---

### 2.3 Data Access Layer (DAL)

```
┌─────────────────────────────────────────────────────────────┐
│              Repository Pattern Implementation                │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │ EmergencyRepo│ │ HospitalRepo │ │ AmbulanceRepo│       │
│  │ - create()   │ │ - find()     │ │ - update()   │       │
│  │ - get()      │ │ - list()     │ │ - get_status()│      │
│  │ - update()   │ │ - update()   │ │ - get_all()  │       │
│  │ - delete()   │ │ - capacity()  │ │ - filter()   │       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐       │
│  │ OperatorRepo │ │ ProfileRepo  │ │ TimelineRepo │       │
│  │ - auth()     │ │ - generate() │ │ - add_event()│       │
│  │ - get_perms()│ │ - encrypt()  │ │ - get_all()  │       │
│  │ - audit()    │ │ - decrypt()  │ │ - export()   │       │
│  └──────────────┘ └──────────────┘ └──────────────┘       │
│                                                             │
│  ORM/Query Builder:                                        │
│  - SQLAlchemy for type-safe queries                        │
│  - Connection pooling for performance                      │
│  - Transaction management                                  │
│  - Query optimization (indexed columns)                    │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                    Caching Layer                             │
│                    (Optional - Redis)                        │
│  - Session storage                                          │
│  - Frequently accessed data (hospitals, ambulances)        │
│  - Query result caching (TTL-based)                        │
│  - Distributed caching for horizontal scaling              │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                   Database Layer                             │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ Primary Database: SQLite                             │  │
│  │                                                       │  │
│  │ Tables:                                               │  │
│  │ • emergencies                                         │  │
│  │ • ambulances                                          │  │
│  │ • hospitals                                           │  │
│  │ • operators                                           │  │
│  │ • qr_profiles                                         │  │
│  │ • incident_timeline                                   │  │
│  │ • assignments                                         │  │
│  │ • audit_logs                                          │  │
│  │ • notifications                                       │  │
│  │ • analytics_snapshots                                │  │
│  │                                                       │  │
│  │ Indexes:                                              │  │
│  │ • emergencies(status, reported_time)                 │  │
│  │ • emergencies(location)                              │  │
│  │ • ambulances(current_status, location)               │  │
│  │ • hospitals(location, status)                        │  │
│  │ • incident_timeline(emergency_id, timestamp)         │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ File Storage (SQLite Blob or FileSystem)             │  │
│  │ • QR code PNG files                                   │  │
│  │ • Medical profile attachments                         │  │
│  │ • Incident photos/videos                             │  │
│  │ • Report PDFs                                         │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

### 2.4 Real-Time Communication

```
┌─────────────────────────────────────────────────────────────┐
│                  Real-Time Update Mechanism                  │
│                                                               │
│  Option 1: Server-Sent Events (SSE)                         │
│  - One-way: Server → Client                                 │
│  - Lower overhead than WebSocket                            │
│  - Built on HTTP, no special proxying needed                │
│  - Perfect for dashboard updates                            │
│                                                               │
│  Option 2: WebSocket (optional)                             │
│  - Bidirectional communication                              │
│  - Lower latency for bidirectional data                     │
│  - Used for voice input/output                              │
│                                                               │
│  Implementation:                                             │
│  - Flask-SSE or Flask-SocketIO                              │
│  - Broadcast to all connected clients                       │
│  - Channel-based routing (by agency/region)                 │
│  - Heartbeat/keepalive mechanism                            │
│  - Auto-reconnection with exponential backoff               │
│  - Message buffering during client disconnect               │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

---

### 2.5 Integration Architecture

```
┌─────────────────────────────────────────────────────────────┐
│              LifeLine AI Command Center                      │
└─────────────────────────────────────────────────────────────┘
        ↓           ↓           ↓           ↓
    ┌───────┬───────┬───────┬───────┐
    │       │       │       │       │
    ↓       ↓       ↓       ↓       ↓
┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Hospital│ │GPS/GPS │ │Weather │ │Mapping │ │Telecom │
│APIs    │ │Tracking│ │APIs    │ │APIs    │ │APIs    │
└────────┘ └────────┘ └────────┘ └────────┘ └────────┘
    │          │          │          │          │
    └──────────┴──────────┴──────────┴──────────┘
              ↓
    Integration Layer
    - Request/Response transformation
    - Error handling & retry
    - Rate limiting
    - Authentication bridging
```

---

## 3. Data Flow Diagrams

### 3.1 Emergency Intake Flow

```
┌──────────────┐
│ Caller dials │
│  911 or app  │
└──────┬───────┘
       │
       ↓
┌──────────────────────┐
│ Emergency Intake     │
│ Agent receives call  │
├──────────────────────┤
│ • Transcription (STT)│
│ • NLP extraction     │
│ • Data validation    │
│ • Geocoding location │
└──────┬───────────────┘
       │ Valid request
       ↓
┌──────────────────────┐
│ Database Update      │
│ • Create emergency   │
│ • Generate EM_ID     │
│ • Set initial status │
└──────┬───────────────┘
       │
       ├──→ Hospital Intelligence Agent
       │    (Find suitable hospital)
       │
       ├──→ Ambulance Discovery Agent
       │    (Find nearest ambulance)
       │
       └──→ Risk Assessment Agent
            (Assess risk factors)
            │
            ↓
       ┌──────────────────┐
       │ Decision Support │
       │ Agent combines   │
       │ all inputs       │
       └────────┬─────────┘
                │
                ↓
       ┌──────────────────────┐
       │ Coordination Agent    │
       │ • Dispatch ambulance  │
       │ • Alert hospital      │
       │ • Notify responders   │
       │ • Log to timeline     │
       └────────┬──────────────┘
                │
                ↓
       ┌──────────────────────┐
       │ Real-time Updates    │
       │ • Dashboard update    │
       │ • Caller notification │
       │ • Agency broadcasts   │
       └──────────────────────┘
```

### 3.2 Ambulance Dispatch & Tracking Flow

```
┌──────────────────────┐
│ Ambulance assigned   │
│ to emergency         │
└──────┬───────────────┘
       │
       ↓
┌──────────────────────┐
│ Ambulance Discovery  │
│ Agent updates status │
│ to "Responding"      │
└──────┬───────────────┘
       │
       ├─────────────────┐
       │                 │
       ↓                 ↓
   ┌────────────┐   ┌──────────────┐
   │Send route  │   │Update DB     │
   │to driver   │   │with location │
   │(GPS)       │   │and status    │
   └────┬───────┘   └──────┬───────┘
        │                  │
        │ (Every 5 sec)    │
        │                  │
        ↓                  ↓
   ┌────────────────────────────┐
   │ Route Intelligence Agent    │
   │ • Calculate new ETA         │
   │ • Check for obstacles       │
   │ • Traffic updates           │
   └───────┬────────────────────┘
           │
           ↓
   ┌────────────────────────────┐
   │ Real-time Updates to        │
   │ Dashboard & Caller          │
   │ • ETA countdown             │
   │ • Driver position           │
   │ • Route visualization       │
   └───────┬────────────────────┘
           │
           ├─→ Ambulance arrives at scene
           │   (Status: "At Scene")
           │
           ├─→ Starts transport to hospital
           │   (Status: "In Transit")
           │
           ├─→ Arrives at hospital
           │   (Status: "At Hospital")
           │
           └─→ Handoff complete
               (Status: "Resolved")
```

---

## 4. Component Interactions

### 4.1 Component Matrix

| Component | Depends On | Calls | Frequency |
|-----------|-----------|-------|-----------|
| Emergency Intake | Voice API, Geocoding | Hospital, Ambulance, Risk | Per call |
| Hospital Agent | Hospital DB, Network | Decision Support | <1 sec |
| Ambulance Agent | GPS API, Fleet DB | Route, Decision Support | 5 sec |
| Route Agent | Maps API, Traffic | Risk Assessment | Per update |
| Risk Agent | Weather API, Hazard DB | Decision Support | Per update |
| Decision Support | All agents | Coordination | <500ms |
| Coordination | Decision outputs | All agencies | Real-time |
| Prediction | Historical data, ML | Analytics, Dashboard | Hourly |
| Analytics | Database | Dashboard, Export | Per request |

---

## 5. API Architecture

### 5.1 RESTful Endpoint Structure

```
/api/v1/
├── /auth
│   ├── POST /login
│   ├── POST /logout
│   └── POST /refresh-token
├── /emergencies
│   ├── GET / (list with filters)
│   ├── POST / (create new)
│   ├── GET /{id} (details)
│   ├── PATCH /{id} (update)
│   ├── DELETE /{id}
│   └── /{id}/timeline (get timeline)
├── /ambulances
│   ├── GET / (list all)
│   ├── GET /{id} (details)
│   ├── PATCH /{id} (update location/status)
│   └── /{id}/assign (assign to emergency)
├── /hospitals
│   ├── GET / (list with capacity)
│   ├── GET /{id} (details)
│   ├── PATCH /{id} (update capacity)
│   └── /{id}/accept (accept patient)
├── /routes
│   ├── POST / (calculate route)
│   ├── GET /{id} (get cached route)
│   └── /optimize (optimize for multiple stops)
├── /predictions
│   ├── GET /hotspots (4-hour forecast)
│   ├── GET /demand (48-hour demand forecast)
│   └── GET /model-info (model metadata)
├── /analytics
│   ├── GET /metrics (operational metrics)
│   ├── GET /incidents (incident analysis)
│   ├── GET /resources (resource utilization)
│   └── POST /export (generate reports)
├── /profiles
│   ├── POST / (create QR profile)
│   ├── GET /{id} (retrieve profile)
│   ├── PATCH /{id} (update profile)
│   └── /{id}/qr (get QR code)
└── /agencies
    ├── GET / (list agencies)
    ├── GET /{id} (agency details)
    └── /{id}/messages (coordination)
```

### 5.2 API Authentication

```
Authorization: Bearer <JWT_TOKEN>

Token Structure:
{
  "iss": "lifeline-ai",
  "sub": "operator_123",
  "role": "dispatcher",
  "agency": "police",
  "exp": 1686000000,
  "iat": 1685996400,
  "permissions": ["read:emergencies", "write:dispatch", "read:analytics"]
}
```

---

## 6. Database Schema

### 6.1 Key Tables

```sql
CREATE TABLE emergencies (
  id TEXT PRIMARY KEY,
  caller_phone TEXT NOT NULL,
  caller_location POINT NOT NULL,
  emergency_type ENUM,
  severity INT (1-10),
  status ENUM,
  assigned_ambulance_id TEXT,
  assigned_hospital_id TEXT,
  reported_time TIMESTAMP,
  resolved_time TIMESTAMP,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX (status, reported_time),
  INDEX (caller_location)
);

CREATE TABLE ambulances (
  id TEXT PRIMARY KEY,
  driver_name TEXT,
  driver_phone TEXT,
  current_location POINT,
  status ENUM,
  current_assignment_id TEXT,
  last_update TIMESTAMP,
  created_at TIMESTAMP,
  updated_at TIMESTAMP,
  INDEX (status, current_location)
);

CREATE TABLE hospitals (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  address TEXT,
  location POINT NOT NULL,
  phone TEXT,
  status ENUM,
  total_beds INT,
  available_icu_beds INT,
  available_general_beds INT,
  available_emergency_beds INT,
  wait_time_minutes INT,
  last_updated TIMESTAMP,
  created_at TIMESTAMP,
  updated_at TIMESTAMP,
  INDEX (status, location)
);

CREATE TABLE incident_timeline (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  emergency_id TEXT NOT NULL,
  event_type ENUM,
  actor_type ENUM,
  actor_id TEXT,
  description TEXT,
  metadata JSON,
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  created_at TIMESTAMP,
  FOREIGN KEY (emergency_id) REFERENCES emergencies(id),
  INDEX (emergency_id, timestamp)
);

CREATE TABLE audit_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  operator_id TEXT NOT NULL,
  action TEXT,
  resource_type TEXT,
  resource_id TEXT,
  changes JSON,
  ip_address TEXT,
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX (operator_id, timestamp)
);
```

---

## 7. Security Architecture

### 7.1 Security Layers

```
┌─────────────────────────────────────┐
│ 1. Network Security                 │
│ • SSL/TLS encryption (1.3)          │
│ • HTTPS only                        │
│ • HSTS headers                      │
│ • Rate limiting per IP              │
│ └─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│ 2. Application Security             │
│ • CSRF protection                   │
│ • XSS prevention (CSP)              │
│ • Input validation                  │
│ • SQL injection prevention          │
│ • CORS configuration                │
│ └─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│ 3. Authentication & Authorization   │
│ • JWT tokens with exp               │
│ • MFA for high-privilege ops        │
│ • Session management                │
│ • Role-based access (RBAC)          │
│ │ • API key for integrations        │
│ └─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│ 4. Data Security                    │
│ • AES-256 encryption (at rest)      │
│ • Field-level encryption (PII)      │
│ • Secure key management             │
│ • Database transaction isolation    │
│ • Backup encryption                 │
│ └─────────────────────────────────────┘
           ↓
┌─────────────────────────────────────┐
│ 5. Audit & Compliance               │
│ • Immutable audit logs              │
│ • Access logs                       │
│ • Change tracking                   │
│ • Data retention policies           │
│ • Regular security audits           │
│ └─────────────────────────────────────┘
```

---

## 8. Performance Optimization

### 8.1 Caching Strategy

```
Layer 1: Browser Cache
├── Static assets (CSS, JS, images) - 1 year
├── API responses - 5 minutes
└── User preferences - Session

Layer 2: Application Cache (Optional Redis)
├── Hospital list - 10 minutes
├── Ambulance status - 1 minute
├── Operator permissions - 30 minutes
└── API responses - 5 minutes

Layer 3: Database
├── Connection pooling (20 connections)
├── Query result caching
├── Prepared statements
└── Indexes on frequently queried columns
```

### 8.2 Load Balancing Strategy

```
                    Request
                       ↓
                   Nginx (LB)
                   ↙    ↓    ↘
              Flask1  Flask2  Flask3
                  ↓      ↓      ↓
              SQLite (Single instance)
                      ↓
              Backup (Hourly)
```

---

## 9. Deployment Architecture

### 9.1 Docker Containerization

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 5000
CMD ["python", "app.py"]
```

### 9.2 Deployment Topology

```
┌─────────────────────────────────────┐
│ Docker Container                    │
├─────────────────────────────────────┤
│ • Flask Application                 │
│ • Python Workers (Gunicorn)         │
│ • SQLite Database                   │
│ • Static file server                │
└─────────────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Reverse Proxy (Nginx)               │
│ • Load balancing                    │
│ • SSL/TLS termination               │
│ • Static file caching               │
│ • GZIP compression                  │
└─────────────────────────────────────┘
         ↓
┌─────────────────────────────────────┐
│ Monitoring & Logging                │
│ • Prometheus metrics                │
│ • ELK Stack (optional)              │
│ • Application logs                  │
│ • System metrics                    │
└─────────────────────────────────────┘
```

---

## 10. Disaster Recovery

### 10.1 Backup Strategy

```
Hourly Incremental Backups
        ↓
Daily Full Backups (2 AM UTC)
        ↓
Encrypted Cloud Storage (AWS S3 / Azure Blob)
        ↓
Monthly Backup Verification (Restore tests)
        ↓
Disaster Recovery Drills (Quarterly)
```

### 10.2 Recovery Scenarios

| Scenario | RTO | RPO | Steps |
|----------|-----|-----|-------|
| DB Corruption | 15 min | 15 min | Restore from latest backup |
| Server Failure | 30 min | 1 hour | Rebuild container, restore DB |
| Data Center Down | 1 hour | 15 min | Failover to backup datacenter |
| Complete System Loss | 4 hours | 1 hour | Full rebuild from backup |

---

## 11. Monitoring & Observability

### 11.1 Key Metrics to Monitor

```
Application Metrics:
- Request latency (p50, p95, p99)
- Error rate (4xx, 5xx)
- API endpoint response time
- Background job execution time
- Database query time
- Cache hit ratio

Business Metrics:
- Active emergencies count
- Average response time
- Hospital bed utilization
- Ambulance utilization rate
- Prediction accuracy

Infrastructure Metrics:
- CPU utilization
- Memory usage
- Disk space
- Network I/O
- Database connections
```

### 11.2 Alerting Thresholds

```
Critical Alerts:
- Response time > 5 seconds
- Error rate > 5%
- Database connection pool > 80%
- Disk space < 10%
- System uptime < 99%

Warning Alerts:
- Response time > 2 seconds
- Error rate > 1%
- Memory usage > 80%
- Cache hit ratio < 50%
```

---

## Architecture Evolution

### Current (MVP)
- Monolithic Flask application
- Single SQLite database
- Server-Sent Events for real-time
- Synchronous request handling

### Future (Scale Phase)
- Microservices architecture
- PostgreSQL with read replicas
- Message queue (RabbitMQ/Kafka)
- Async job processing
- Kubernetes orchestration
- Multi-region deployment

---

## Document Control

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | May 31, 2026 | Initial architecture specification |

