### Brocode Customizations

## 1. Multi-Store Management

Stores are represented using ERPNext Warehouses

Supports multiple stores within a single company

Each store maintains independent stock using core ERPNext inventory


## 2. Role-Based Access Control

System supports the following roles:

Admin Executive

Store Manager

Group Store Manager

L1 User

L2 User

Access is enforced using User Permissions, not UI-level filtering

Users can access only the stores explicitly assigned to them


## 3. Store Request Management

Custom Store Request DocType introduced to manage item/asset requests

Requests contain:

Requesting store

Requested items and quantities

Requesting user

Workflow state

Acts as a business control layer over ERPNext Stock Entry

##4. Workflow-Driven Approval Lifecycle

Store Requests follow a defined workflow:

Draft → Submitted → Approved / Rejected → Issued / Cancelled

Workflow transitions are role-restricted

Approval is mandatory before stock movement

## 5. ERPNext Stock Integration

Approved Store Requests automatically generate Stock Entry

Stock movement uses ERPNext core stock logic

Stock Entry is linked back to the originating Store Request

Prevents duplicate or unauthorized stock issuance

## 6. Data Isolation & Security

Cross-store visibility is prevented using backend permission checks

L1 users see only their own requests

L2 users see requests within their permitted stores

Admin Executive has unrestricted access

## 7. Cancellation Handling

Store Requests cannot be cancelled if a Stock Entry exists

Ensures inventory consistency

Enforced via server-side validation

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH

bench get-app erpnext
bench get-app https://github.com/Jishnusuni/brocode_customizations.git --branch develop

bench --site <your-site-name> install-app erpnext
bench --site <your-site-name> install-app brocode_customizations

bench --site <your-site-name> migrate
```
