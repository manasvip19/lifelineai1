# LifeLine AI Command Center - Workflows & User Journeys

**Version:** 1.0  
**Date:** May 31, 2026

---

## 1. Core System Workflows

### 1.1 Emergency Reporting Workflow

#### Flow: Citizen Reports Emergency (Voice)

```
START: Citizen dials 911 or opens app
   ↓
Audio connection established with voice system
   ↓
System: "Emergency reporting system active. Tell us what happened."
   ↓
Caller: "I was in a car accident at Gachibowli"
   ↓
Speech-to-Text transcription
   ↓
NLP extracts:
   • Location: "Gachibowli"
   • Type: "Accident"
   • Severity: "High" (inferred from "car accident")
   ↓
System: "Car accident at Gachibowli. Correct?"
   ↓
Caller: "Yes, I'm hurt"
   ↓
System: "Are you able to move? Are you injured?"
   ↓
Caller: "My leg hurts"
   ↓
System: Severity updated to 8/10
   ↓
System: "Ambulance being sent. ETA is 5 minutes. Stay on the line."
   ↓
Emergency Report Created:
   • ID: EMR-20260531-001
   • Caller: Verified phone number
   • Type: Road Accident
   • Severity: 8/10
   • Location: Gachibowli (geo-verified)
   • Status: Reported
   ↓
Dashboard updated (real-time)
   ↓
Ambulance assigned: AMB-045 (2.3km away)
   ↓
Hospital selected: Gachibowli Hospital (Available capacity)
   ↓
Caller: "Ambulance is coming. ETA 5 minutes."
   ↓
Responder at scene → Caller confirmed safe
   ↓
END: Emergency resolved at hospital
```

#### Flow: Citizen Reports Emergency (Mobile App/Web Form)

```
START: User opens app
   ↓
Emergency Intake Form:
   □ Emergency Type: [Select from dropdown]
   □ Location: [Current location / Manual entry]
   □ Severity: [1-10 scale or descriptor]
   □ Additional Info: [Text area]
   □ Medical Conditions: [Optional pre-filled from QR]
   ↓
User enters information:
   • Type: "Medical Emergency"
   • Location: [Automatically detected GPS or manual]
   • Severity: "Very severe (chest pain)"
   ↓
Form validation:
   • All required fields filled? ✓
   • Location valid? ✓
   • Severity reasonable? ✓
   ↓
Submit button clicks
   ↓
API Call: POST /api/v1/emergencies
   {
     "caller_phone": "+919876543210",
     "location": {"lat": 17.3850, "lng": 78.4867},
     "type": "Medical",
     "severity": 9,
     "description": "Severe chest pain"
   }
   ↓
Emergency created in database:
   • ID: EMR-20260531-002
   • Status: Reported (timestamp)
   ↓
System selects:
   • Nearest Ambulance: AMB-067 (1.5km, 3 min ETA)
   • Best Hospital: Apollo Hospital (Capacity available)
   ↓
Dashboard shows:
   • Emergency added to live feed
   • Ambulance highlighted on map
   • Route drawn to hospital
   ↓
User receives confirmation:
   ✓ Emergency ID: EMR-20260531-002
   ✓ Ambulance ETA: 3 minutes
   ✓ Hospital: Apollo Hospital, Banjara Hills
   ✓ Driver Phone: [Clickable to call]
   ↓
Real-time tracking begins:
   • User sees ambulance position on map
   • ETA updates every 30 seconds
   • Audio notifications for milestones
   ↓
END: Ambulance arrives and picks up user
```

---

### 1.2 Ambulance Dispatch & Response Workflow

```
START: Emergency emergency reported
   ↓
DISPATCH AGENT RECEIVES ALERT
   ├─ Emergency ID: EMR-20260531-001
   ├─ Type: Accident
   ├─ Severity: 8/10
   ├─ Location: Gachibowli
   └─ Nearest Ambulances: [List with distance]
   ↓
SYSTEM AUTO-ASSIGNMENT (< 100ms)
   ├─ Ambulance: AMB-045
   ├─ Distance: 2.3 km
   ├─ ETA: 5 minutes
   ├─ Equipment: Oxygen, Stretcher, Defibrillator
   └─ Driver: Raj Kumar
   ↓
AMBULANCE RECEIVES DISPATCH NOTIFICATION
   ├─ App alert: "Dispatch received"
   ├─ Emergency details shown
   ├─ Route to location displayed
   ├─ Caller phone: 9876543210
   └─ Driver: Taps "Accept" or "Decline"
   ↓
[If Accepted]
   ├─ Status: Responding
   ├─ Audio navigation begins
   ├─ Base receives confirmation
   └─ Dashboard updates (real-time)
   ↓
[If Declined]
   ├─ Next nearest ambulance auto-assigned
   └─ Process repeats
   ↓
AMBULANCE EN ROUTE
   ├─ GPS position updated every 5 seconds
   ├─ Real-time position shown on dashboard
   ├─ ETA recalculated based on traffic
   ├─ Alternative routes suggested if needed
   ├─ Caller sees ambulance approaching
   └─ Dispatcher monitors progress
   ↓
AMBULANCE ARRIVES AT SCENE
   ├─ Driver marks "At Scene"
   ├─ Status changes: "At Scene"
   ├─ Caller greeted by paramedics
   ├─ Paramedics assess patient
   ├─ Vitals recorded: BP, HR, O2, Temp
   ├─ Paramedics note: "Alert, responsive, moderate pain"
   └─ Patient age: 38, Medical history: Hypertension
   ↓
PATIENT ASSESSED
   ├─ QR Medical Profile scanned (if available)
   │  └─ Blood Type: O+
   │  └─ Allergies: Penicillin
   │  └─ Current Meds: Lisinopril
   │  └─ Emergency Contact: Wife (9876543211)
   │
   ├─ Or manual medical history entry
   └─ Assessment notes logged
   ↓
PATIENT LOADED INTO AMBULANCE
   ├─ Status: "In Transit to Hospital"
   ├─ IV started if needed
   ├─ Oxygen provided if needed
   ├─ Paramedic notes sent to hospital
   ├─ Route set to: Apollo Hospital
   └─ Hospital pre-alert sent
   ↓
HOSPITAL RECEIVES PRE-ALERT
   ├─ Notification: "Incoming patient - Accident victim"
   ├─ Patient Age: 38
   ├─ Injury Type: Leg fracture, chest pain
   ├─ Vitals: BP 140/90, HR 92, O2 95%
   ├─ Hospital confirms bed available
   ├─ Emergency room prepares
   └─ Doctor assigned
   ↓
AMBULANCE EN ROUTE TO HOSPITAL
   ├─ Real-time position tracked
   ├─ ETA: 8 minutes
   ├─ Paramedics monitor patient vitals
   ├─ Any deterioration triggers alert
   └─ Dispatcher notified if status changes
   ↓
AMBULANCE ARRIVES AT HOSPITAL
   ├─ Status: "At Hospital"
   ├─ Paramedics hand off to hospital staff
   ├─ Patient transferred to stretcher
   ├─ Hospital staff receives patient
   ├─ Paramedics provide verbal handoff
   ├─ Incident timeline logs handoff time
   └─ Medical records transferred
   ↓
EMERGENCY MARKED COMPLETE
   ├─ Status: "Resolved"
   ├─ Resolved time: [Timestamp]
   ├─ Ambulance status: "At Hospital" → "Available" (after cleanup)
   ├─ Dispatcher logs incident
   ├─ Patient emergency ID linked to hospital admission
   └─ Analysis begins for improvement
   ↓
END: Emergency resolved, ambulance returns to service
```

---

### 1.3 Hospital Intake & Patient Admission Workflow

```
START: Hospital receives pre-alert from ambulance
   ↓
HOSPITAL DASHBOARD ALERT
   ├─ Pop-up notification: "Incoming patient - 5 min ETA"
   ├─ Emergency ID: EMR-20260531-001
   ├─ Patient condition: Accident victim, leg fracture
   ├─ Paramedic notes: "Alert, responsive, vitals stable"
   └─ Hospital staff clicks "View Details"
   ↓
HOSPITAL PREPARES
   ├─ Available beds checked:
   │  └─ ICU beds: 2 available
   │  └─ General beds: 8 available
   │  └─ Emergency beds: 3 available
   │
   ├─ Decision: Admit to Emergency department
   ├─ Emergency room prepared
   ├─ Doctor on call alerted
   ├─ Trauma kit prepared
   └─ Hospital marks "Accepting" in system
   ↓
AMBULANCE ARRIVES
   ├─ Ambulance notifies hospital: "Arrived"
   ├─ Hospital staff goes to ambulance bay
   ├─ Patient transferred to hospital stretcher
   ├─ Paramedics provide handoff report
   ├─ Vital signs transmitted
   └─ Medical history reviewed
   ↓
PATIENT CHECKED IN
   ├─ Hospital updates status: "At Hospital"
   ├─ Patient moved to emergency room
   ├─ Initial assessment by doctor
   ├─ Vitals recorded: BP 138/88, HR 90, O2 96%
   ├─ X-ray ordered for leg
   ├─ Pain medication administered
   └─ Family notified by hospital
   ↓
INCIDENT TIMELINE UPDATED
   ├─ "Patient arrived at hospital" [Timestamp]
   ├─ "Patient assigned to Emergency Room"
   ├─ "Initial assessment completed"
   ├─ "Imaging ordered"
   └─ Total response time: 18 minutes (from call to hospital)
   ↓
HOSPITAL BED UPDATED
   ├─ Emergency bed count: 3 → 2 available
   ├─ Hospital dashboard shows: "2 emergency beds available"
   ├─ System recommends reducing further patient assignments to this hospital
   └─ Other ambulances notified of reduced capacity
   ↓
SYSTEM ANALYTICS UPDATED
   ├─ Response Time: 18 minutes (target: 20 min) ✓
   ├─ Hospital Admission Time: 3 minutes ✓
   ├─ Ambulance Utilization: 23 minutes on scene ✓
   └─ KPI dashboard updated
   ↓
END: Patient admitted, emergency resolved for system
```

---

### 1.4 Dashboard Operator Workflow

#### Scenario: Dispatcher Managing Multiple Emergencies

```
START: Operator logs into dashboard at 9:00 AM
   ↓
DASHBOARD LOADS
   ├─ View: Main SOS Dashboard
   ├─ Active emergencies: 12 (display shows number)
   ├─ Map shows: All emergency locations, ambulances, hospitals
   ├─ Emergency feed shows: Sorted by priority, time
   └─ System status: All green ✓
   ↓
OPERATOR REVIEWS ACTIVE EMERGENCIES
   
   Card 1: EMR-20260531-005
   ├─ Type: Medical Emergency
   ├─ Severity: 9/10 (HIGH)
   ├─ Location: KPHB Colony (3 km from nearest hospital)
   ├─ Ambulance: AMB-089 (2.3 km away)
   ├─ ETA: 4 minutes
   ├─ Hospital: Apollo Hospital (Capacity OK)
   └─ Status: In Transit
   
   Card 2: EMR-20260531-006
   ├─ Type: Road Accident
   ├─ Severity: 7/10
   ├─ Location: HITEC City
   ├─ Ambulance: Not yet assigned
   ├─ Notes: "Multiple vehicles involved"
   └─ Status: Reported (2 min ago)
   
   Card 3: EMR-20260531-007
   ├─ Type: Medical Fall
   ├─ Severity: 4/10
   ├─ Location: Jubilee Hills
   ├─ Ambulance: AMB-045
   ├─ Hospital: Vivekananda Hospital
   └─ Status: At Scene (paramedics assessing)
   ↓
OPERATOR NOTICES UNASSIGNED EMERGENCY (Card 2)
   ├─ High severity accident with multiple vehicles
   ├─ No ambulance assigned
   ├─ Operator clicks on emergency card
   ↓
EMERGENCY DETAIL PANEL OPENS
   ├─ Full emergency details displayed:
   ├─ Location: Opp. Cyber Towers, HITEC City
   ├─ Caller: Rajesh Kumar, 9876543210
   ├─ Details: "3 cars collided, some injuries"
   ├─ Time reported: 9:05 AM (5 min ago)
   ├─ Nearest ambulances:
   │  └─ AMB-023: 1.5 km, 3 min (Available) ← Best choice
   │  └─ AMB-034: 2.1 km, 4 min (Available)
   │  └─ AMB-089: 3.2 km, 6 min (Responding to other call)
   │
   ├─ Hospital recommendations:
   │  └─ Apollo Hospital: 2 km (2 ICU, 5 General beds)
   │  └─ Gachibowli Hospital: 3 km (3 ICU, 2 General beds)
   │  └─ Vivekananda: 4 km (Limited capacity, 1 General bed)
   │
   └─ System recommendation: Assign AMB-023 → Apollo Hospital
   ↓
OPERATOR CONFIRMS AUTO-ASSIGNMENT
   ├─ System has already assigned AMB-023
   ├─ Apollo Hospital pre-alerted
   ├─ Operator notes: "Multiple vehicle collision, notify police"
   ├─ Operator clicks "Dispatch" button
   └─ Dispatch notification sent to ambulance
   ↓
AMBULANCE RECEIVES DISPATCH
   ├─ Driver: "Dispatch received"
   ├─ Emergency details shown on tablet
   ├─ Route to HITEC City displayed
   ├─ Driver accepts: "Accepting dispatch"
   ├─ Status changes: "Responding"
   └─ Operator sees confirmation: AMB-023 en route
   ↓
OPERATOR MULTI-TASKING
   
   While monitoring AMB-023, operator also:
   
   • Monitors Card 1 (EMR-005):
     - Ambulance ETA 2 minutes
     - Hospital ready
     - Operator sees all good
   
   • Monitors Card 3 (EMR-007):
     - At scene for 3 minutes
     - Patient assessment in progress
     - Operator checks: If patient needs to stay at scene
       longer, can reassign if needed
   
   • Watches for new emergencies:
     - Emergency bell notification sounds
     - New emergency appears in feed
     - Type: Medical emergency at shopping mall
     - High severity
     - Operator prioritizes this
   
   ↓
OPERATOR HANDLES NEW EMERGENCY
   ├─ New card appears at top: EMR-20260531-008
   ├─ Location: Forum Sujana Mall (Central location)
   ├─ High severity medical
   ├─ Operator clicks card
   ├─ System suggests ambulance: AMB-067 (1.8 km, 3 min)
   ├─ System suggests hospital: Indraprastha Hospital (1.5 km)
   ├─ Operator approves auto-assignment
   ├─ Ambulance dispatched
   └─ Hospital pre-alerted
   ↓
11:00 AM - SHIFT UPDATE
   ├─ Operator reviews shift analytics:
   ├─ Emergencies handled: 18
   ├─ Average response time: 7.2 minutes ✓
   ├─ On-time rate: 94% ✓
   ├─ Hospital bed utilization: 78%
   ├─ Ambulance utilization: 82%
   └─ No critical incidents
   ↓
OPERATOR CHECKS HEATMAP
   ├─ Switches to Heatmap view
   ├─ Shows emergency density by area
   ├─ High density: HITEC City, Banjara Hills
   ├─ Prediction: Next 4 hours, expect more HITEC City calls
   ├─ Recommendation: Position ambulances strategically
   ├─ Operator reads prediction report
   └─ Notes for next shift
   ↓
END: Operator ends shift, logs out
```

---

### 1.5 Analytics & Decision-Making Workflow

#### Scenario: Hospital Administrator Reviews Performance

```
START: Hospital admin logs into Analytics Dashboard
   ↓
DASHBOARD LOADS
   ├─ Agency filter: "All Hospitals"
   ├─ Time range: "Last 7 days"
   ├─ Status: All metrics calculated
   └─ Dashboard shows key metrics
   ↓
ADMIN REVIEWS KEY METRICS
   
   KPI Overview:
   ├─ Total Emergencies: 487
   ├─ Average Response Time: 8.2 minutes (Target: 8) ⚠
   ├─ Hospital Admission Time: 3.1 minutes (Target: 3) ✓
   ├─ On-time Rate: 92% (Target: 95%) ⚠
   ├─ Hospital Bed Utilization: 81% (Target: 75%)
   └─ System Uptime: 99.87% (Target: 99.9%) ✓
   ↓
ADMIN NOTICES RESPONSE TIME ISSUE
   ├─ Response time slightly above target
   ├─ On-time rate below target
   ├─ Admin clicks on "Response Time" chart
   ↓
RESPONSE TIME DETAIL VIEW
   ├─ Line chart shows hourly response times
   ├─ Pattern visible: Peak between 6-9 PM
   ├─ Time periods with high response time:
   │  └─ Monday-Friday 8-10 AM: 9.5 min average
   │  └─ Friday 6-9 PM: 10.2 min average
   │
   ├─ Breakdown by ambulance type:
   │  └─ Advanced Life Support: 7.8 min average ✓
   │  └─ Basic Life Support: 9.1 min average ⚠
   │  └─ Transport Only: 8.5 min average ✓
   │
   └─ Breakdown by location:
      └─ Central areas: 6.5 min average ✓
      └─ Suburban areas: 10.2 min average ⚠
      └─ Remote areas: 12.5 min average ⚠
   ↓
ADMIN TAKES ACTION
   ├─ Observation: Remote areas have longer response times
   ├─ Decision: Position 2 additional ambulances in suburbs
   ├─ Admin generates recommendation report
   ├─ Shares with fleet management
   ├─ Implements new positioning strategy
   └─ Tracks improvement over next week
   ↓
ADMIN REVIEWS HOSPITAL DATA
   ├─ Switches to hospital utilization view
   ├─ Hospital capacity trends (7-day graph):
   │  └─ Monday: 65% average (low activity)
   │  └─ Tuesday: 72% average
   │  └─ Wednesday: 78% average
   │  └─ Thursday: 85% average (peak)
   │  └─ Friday: 88% average (very high)
   │  └─ Saturday: 76% average
   │  └─ Sunday: 68% average (low activity)
   │
   ├─ Peak hours analysis:
   │  └─ 9-11 AM: High incoming patients
   │  └─ 6-8 PM: Peak hours every day
   │  └─ Weekends: Lower activity
   │
   └─ Admin decision: Increase evening shift staffing on weekdays
   ↓
ADMIN CHECKS INCIDENT ANALYSIS
   ├─ Emergency type breakdown:
   │  ├─ Medical emergencies: 42% (203)
   │  ├─ Road accidents: 28% (136)
   │  ├─ Falls: 18% (87)
   │  └─ Other: 12% (61)
   │
   ├─ Success rate by type:
   │  ├─ Medical: 96% admitted within 20 min
   │  ├─ Accidents: 88% admitted within 20 min ⚠
   │  ├─ Falls: 94% admitted within 20 min
   │  └─ Other: 92% admitted within 20 min
   │
   ├─ Observation: Road accidents have lower success rate
   ├─ Likely cause: Complex injuries, longer treatment time at scene
   └─ Decision: Review trauma response protocol with ambulance teams
   ↓
ADMIN EXPORTS REPORT
   ├─ Clicks "Export Report"
   ├─ Select format: PDF
   ├─ Select date range: Last 7 days
   ├─ Select metrics: All
   ├─ Report generated (2 sec)
   ├─ PDF downloaded: "Weekly_Hospital_Performance_Report.pdf"
   ├─ Includes: Charts, tables, insights, recommendations
   └─ Admin shares with leadership team
   ↓
ADMIN REVIEWS PREDICTIVE INSIGHTS
   ├─ Switches to prediction view
   ├─ Forecast for next 48 hours
   ├─ Predicted hotspots:
   │  ├─ HITEC City: High density predicted (75% confidence)
   │  ├─ Banjara Hills: Moderate density (62% confidence)
   │  └─ Jubilee Hills: Low density (45% confidence)
   │
   ├─ Predicted demand (next 8 hours):
   │  ├─ Medical emergencies: 25-30 expected
   │  ├─ Road accidents: 10-15 expected
   │  ├─ Falls: 8-12 expected
   │  └─ Total: 43-57 expected
   │
   ├─ Recommendation: Position ambulances in HITEC City area
   ├─ Recommendation: Increase hospital staffing
   └─ Admin takes note for shift planning
   ↓
END: Admin completes analysis, logs out
```

---

## 2. User Roles & Workflows

### 2.1 Emergency Dispatcher

#### Role: Dispatch Center Operator
**Responsibilities:**
- Monitor all active emergencies
- Assign ambulances to emergencies
- Reassign ambulances if needed
- Select receiving hospitals
- Manage multi-vehicle incidents
- Communicate with ambulance drivers
- Handle escalations

#### Key Workflows:
1. **Morning Shift Startup**
   - Login to dashboard
   - Check overnight incidents
   - Review any pending escalations
   - Confirm all ambulances available
   - Check hospital capacity status

2. **Handling New Emergency**
   - Review emergency details (priority, location, type)
   - Recommend ambulance assignment
   - Review hospital recommendations
   - Approve or override assignment
   - Monitor ambulance en route
   - Update caller with ETA
   - Monitor hospital preparation

3. **Managing Multiple Incidents**
   - Priority queue management
   - Ambulance reassignment
   - Route optimization
   - Resource allocation across city
   - Communication with other agencies

4. **Shift Handoff**
   - Document pending emergencies
   - Brief next shift
   - Note any issues
   - Review shift metrics

---

### 2.2 Ambulance Paramedic

#### Role: Emergency Responder
**Responsibilities:**
- Respond to dispatch
- Assess patient condition
- Provide pre-hospital care
- Transport patient to hospital
- Communicate with dispatcher
- Document patient information
- Hand off patient to hospital

#### Key Workflows:
1. **Receiving Dispatch**
   - Alert notification received
   - Emergency details reviewed
   - Confirm acceptance or request different ambulance
   - Start navigation to location

2. **At Scene Response**
   - Arrive and ensure scene safety
   - Assess patient condition
   - Scan QR medical profile (if available)
   - Record vital signs
   - Provide emergency care
   - Prepare patient for transport
   - Notify dispatcher of patient status

3. **Patient Transport**
   - Load patient safely
   - Begin transport to hospital
   - Monitor vital signs
   - Communicate changes to hospital
   - Manage patient during transport
   - Notify hospital of ETA

4. **Hospital Handoff**
   - Arrive at hospital
   - Transfer patient to hospital staff
   - Provide verbal handoff
   - Document time of handoff
   - Mark emergency complete
   - Return to service

---

### 2.3 Hospital Administrator

#### Role: Hospital Emergency Department Manager
**Responsibilities:**
- Monitor patient arrivals
- Manage hospital bed capacity
- Prepare emergency rooms
- Review performance metrics
- Plan staffing and resources
- Coordinate with other hospitals
- Manage hospital profile in system

#### Key Workflows:
1. **Morning Setup**
   - Login to hospital dashboard
   - Check bed availability
   - Review overnight admissions
   - Prepare for expected patient load
   - Coordinate with staff

2. **Patient Pre-Alert Management**
   - Receive pre-alert from ambulance
   - Review patient details
   - Assess bed availability
   - Confirm acceptance
   - Prepare emergency room
   - Notify relevant doctors/staff

3. **Patient Reception**
   - Greet ambulance
   - Review handoff information
   - Begin hospital intake process
   - Assign patient to ward
   - Initiate hospital records
   - Continue patient care

4. **Capacity Management**
   - Monitor bed availability in real-time
   - Update system when beds fill/free
   - Coordinate with other hospitals if overcrowded
   - Redirect incoming patients if necessary
   - Plan discharge schedule

5. **Performance Review**
   - Review admission metrics
   - Analyze wait times
   - Review staff performance
   - Plan improvements

---

### 2.4 Command Center Director

#### Role: Emergency Operations Center Director
**Responsibilities:**
- Strategic oversight
- Multi-agency coordination
- Resource allocation decisions
- Policy implementation
- Emergency escalation
- Performance monitoring
- Public communication

#### Key Workflows:
1. **Daily Operations Overview**
   - Review dashboard metrics
   - Check all agencies' status
   - Monitor critical incidents
   - Check system health

2. **Strategic Resource Deployment**
   - Analyze hotspot predictions
   - Recommend ambulance positioning
   - Coordinate with hospitals
   - Allocate resources across city

3. **Incident Escalation**
   - Identify mass casualty incidents
   - Activate disaster response
   - Coordinate inter-agency response
   - Manage media communication

4. **Performance Management**
   - Review weekly metrics
   - Identify improvement areas
   - Plan operational changes
   - Report to government agencies

---

## 3. Exception & Escalation Workflows

### 3.1 Mass Casualty Incident (MCI) Workflow

```
START: Multiple emergencies reported at same location
   ↓
SYSTEM DETECTION
   ├─ Criteria met:
   │  ├─ 5+ emergencies in <100m radius
   │  ├─ Within <5 minutes
   │  └─ Same incident type (e.g., building collapse)
   │
   └─ Automatic alert: "MASS CASUALTY INCIDENT"
   ↓
ESCALATION TRIGGERED
   ├─ Command Center director notified
   ├─ All available ambulances prioritized
   ├─ Hospital administrators alerted
   ├─ Police/Fire departments notified
   ├─ Additional paramedics dispatched
   └─ Emergency operations center activated
   ↓
INCIDENT COMMAND SYSTEM (ICS)
   ├─ Incident Commander appointed
   ├─ Triage area established
   ├─ Transport area organized
   ├─ Hospital coordination activated
   ├─ Resources from multiple agencies coordinated
   └─ Real-time communication maintained
   ↓
HOSPITAL PREPARATION
   ├─ All hospitals notified
   ├─ Non-critical patients discharged early
   ├─ Operating rooms prepared
   ├─ Additional staff called in
   ├─ Surge capacity activated
   └─ Patient distribution coordinated
   ↓
ONGOING MANAGEMENT
   ├─ Dispatcher tracks all 30+ patients
   ├─ Real-time patient location map
   ├─ Hospital capacity continuously monitored
   ├─ Ambulance utilization optimized
   └─ Command center provides overall coordination
   ↓
POST-INCIDENT REVIEW
   ├─ Incident timeline reviewed
   ├─ Response effectiveness analyzed
   ├─ Improvements identified
   └─ After-action report generated
   ↓
END: MCI resolved, normal operations resumed
```

### 3.2 Ambulance Breakdown Workflow

```
START: Ambulance en route to hospital
   ↓
AMBULANCE REPORTS MECHANICAL ISSUE
   ├─ Driver: "AMB-045 engine overheating, can't continue"
   ├─ Status: "In Transit"
   ├─ Location: Highway near X
   ├─ Patient condition: Stable
   └─ Hospital: 8 km away
   ↓
DISPATCHER RECEIVES ALERT
   ├─ Escalation notification sent
   ├─ Dashboard shows: "AMB-045 Breakdown"
   ├─ Location and patient info displayed
   └─ System suggests: Nearest ambulance for transfer
   ↓
REASSIGNMENT PROCESS
   ├─ Nearest available ambulance: AMB-067 (3 km away)
   ├─ ETA to assist: 6 minutes
   ├─ Both ambulances identified
   ├─ Dispatcher coordinates transfer
   └─ Patient safely transferred to backup ambulance
   ↓
BREAKDOWN MANAGEMENT
   ├─ AMB-045 marked "Out of Service"
   ├─ Mechanical support called
   ├─ Tow truck dispatched
   ├─ Ambulance removed from fleet
   ├─ Maintenance scheduled
   └─ Backup ambulance brought into service
   ↓
EMERGENCY CONTINUES
   ├─ Patient safely transferred
   ├─ Hospital arrival on time
   ├─ No delay to patient care
   ├─ Incident logged
   └─ System learns from event
   ↓
END: Patient delivered, ambulance repaired
```

### 3.3 Hospital Closure Workflow

```
START: Hospital announces closure (e.g., COVID outbreak)
   ↓
HOSPITAL UPDATES SYSTEM
   ├─ Hospital status: "Closed for new admissions"
   ├─ Reason: "Internal emergency"
   ├─ Duration: 24 hours
   └─ System notifies dispatcher
   ↓
SYSTEM IMPACT
   ├─ Hospital removed from recommendations
   ├─ In-transit patients redirected
   ├─ Next best hospital selected
   ├─ All ambulances en route notified
   ├─ Patients rerouted (if time permits)
   └─ Alternative hospitals highlighted
   ↓
ACTIVE PATIENT MANAGEMENT
   ├─ Any patients already pre-alerted:
   │  ├─ Hospital notifies ambulance
   │  ├─ Alternative hospital provided
   │  ├─ New route calculated
   │  └─ ETA updated
   │
   ├─ Dispatcher manually manages rerouting
   ├─ System suggests best alternatives
   └─ Operator confirms reassignment
   ↓
CAPACITY REDISTRIBUTION
   ├─ Load redistributed to other hospitals
   ├─ System monitors new hospital capacities
   ├─ Demand increased at alternatives
   ├─ System triggers demand predictions
   ├─ Command center may declare surge
   └─ Additional resources deployed if needed
   ↓
HOSPITAL REOPENS
   ├─ Hospital updates status: "Open for new admissions"
   ├─ Bed count updated
   ├─ Gradually added back to recommendations
   ├─ Load rebalanced across hospitals
   └─ Normal operations resumed
   ↓
END: Disruption handled, services normalized
```

---

## 4. Special Use Cases

### 4.1 Pediatric Emergency Workflow

```
Special considerations:
• Alert shows: "PEDIATRIC PATIENT"
• Age: [Auto-display]
• Hospital selection prioritizes pediatric specialists
• Ambulance equipped for pediatrics
• Parent/guardian contact prioritized
• Different dosage calculations for medications
• Pediatric emergency room prepared
• Pediatrician on call notified
```

### 4.2 Geriatric Emergency Workflow

```
Special considerations:
• Alert shows: "ELDERLY PATIENT"
• Age: [Auto-display]
• QR profile likely to have multiple medications
• Fall risk considered
• Mental health status assessed
• Family/caregiver notified
• Geriatric-friendly hospital selected
• Extended assessment time allowed
• Social services coordinated
```

### 4.3 Psychiatric Emergency Workflow

```
Special considerations:
• Alert shows: "PSYCHIATRIC EMERGENCY"
• Safety assessment critical
• Mental health facility location prioritized
• Police coordination may be needed
• De-escalation protocol activated
• Paramedics trained in mental health
• Hospital psychiatric unit prepared
• Family/caregiver involvement
• Documentation of mental state
```

---

## 5. Mobile App Workflows

### 5.1 Mobile User Emergency Reporting

```
Screen 1: Home Screen
├─ [SOS Button - Red, large]
├─ "Recent Emergencies"
├─ "My Medical Profile"
├─ "Emergency Contacts"
└─ "Help"

User taps: [SOS Button]
   ↓
Screen 2: Emergency Type Selection
├─ □ Medical Emergency
├─ □ Road Accident
├─ □ Fire/Hazard
├─ □ Other

User selects: "Medical Emergency"
   ↓
Screen 3: Severity Assessment
├─ Slider: 1 -------- 10
├─ Labels: Mild ... Severe
├─ Suggestion: "Severe chest pain = 8-9"
├─ User sets: 8
└─ [Next]

Screen 4: Confirm Location
├─ Map showing current location
├─ "Current location: [Address]"
├─ [Use Current] or [Enter Manual]
└─ [Next]

Screen 5: Confirm & Send
├─ Review:
│  ├─ Type: Medical Emergency
│  ├─ Severity: 8/10
│  ├─ Location: [Address]
│  └─ Caller: [Phone]
│
├─ [Send Emergency Alert]
└─ [Cancel]

Emergency sent
   ↓
Screen 6: Live Tracking
├─ "Emergency ID: EMR-20260531-009"
├─ "Ambulance ETA: 5 minutes"
├─ Map with ambulance approaching
├─ "Driver: Raj Kumar"
├─ "Driver Phone: [Clickable]"
├─ [Live Map View]
└─ "Ambulance arriving in 3 minutes"

Ambulance arrives
   ↓
Screen 7: Confirmation
├─ "✓ Ambulance has arrived"
├─ "Paramedics heading to you"
└─ Emergency tracking continues

Patient at hospital
   ↓
Screen 8: Follow-up
├─ "✓ Emergency resolved"
├─ "Patient admitted to [Hospital]"
├─ "Hospital: [Phone]"
├─ "Rate this emergency response"
│  └─ [⭐⭐⭐⭐⭐] feedback
└─ [Close]
```

---

## 6. Voice-Only Workflow (for Accessibility)

```
Phone Call: Elderly person dials 911
   ↓
System: "Emergency reporting system. Tell us what happened."
   ↓
Caller: "I fell and can't get up. My hip hurts bad."
   ↓
System: "Are you hurt? Rate the pain 1-10."
   ↓
Caller: "It's a 9. I can't move."
   ↓
System: "Where are you?"
   ↓
Caller: "I'm at home, 123 Oak Street, Apartment 5B"
   ↓
System: "123 Oak Street, Apartment 5B. Is that correct?"
   ↓
Caller: "Yes."
   ↓
System: [Geocoding address]
System: "Medical emergency, fall at home with high pain. Ambulance being sent. ETA is 6 minutes."
   ↓
System: "Stay on the line. Help is coming."
   ↓
[Ambulance arrives]
System: "Ambulance has arrived. Paramedics are coming to you."
   ↓
[Paramedics assess and transport]
System: "You are being taken to City Hospital. We will be there in 12 minutes."
   ↓
[Patient at hospital]
System: "You have been admitted to City Hospital. Thank you for calling."
```

---

## Document Control

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | May 31, 2026 | Initial workflow and user journey documentation |

