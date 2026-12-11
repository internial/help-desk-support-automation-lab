# Device Lifecycle & MDM/Sortly Workflow (Practice)

This is a simple process for handling company devices. Use test/fake data in this lab.

## 1. New hire device issue
1. Confirm request and manager approval.
2. Pick an available device from inventory (`inventory/device-inventory.csv`).
3. Record asset tag, serial, assigned user, department, and issue date.
4. Set up/sign in account as required by policy (use approved process).
5. Enroll/check device in MDM (if used) and confirm compliance.
6. Update Sortly (or inventory record) with assignment and condition.
7. Give device to user and confirm they can sign in.

**Ticket note to include:** who received device, asset tag, MDM enrolled, records updated.

## 2. Broken device / troubleshooting
1. Confirm the problem and business impact.
2. Check basics (restart, updates, storage, network, MDM status) as appropriate.
3. If issue continues, document steps and decide repair vs replacement.
4. Keep user updated and record status in Jira.

## 3. Replacement / insurance exchange
1. Confirm damage/loss and required approval/insurance steps.
2. Issue temporary or replacement device.
3. Transfer required access/data using approved method.
4. Update MDM: retire/lock old device as appropriate; enroll new device.
5. Update Sortly/inventory: old device status, new device assignment, dates, notes.
6. Record ticket resolution and user confirmation.

## 4. Return / offboarding
1. Collect device and accessories.
2. Confirm data backup/transfer approval.
3. Remove/disable access per offboarding process.
4. Wipe/reset device using approved procedure.
5. Update MDM and Sortly/inventory (unassigned, in stock/retired/disposed).
6. Document final status.

## Minimum fields to track
- Asset tag, device type, model, serial
- Assigned user/department
- Status (In Stock, Assigned, Replacement Pending, Retired)
- MDM enrolled / MDM record updated
- Sortly updated
- Last action and date
- Notes (incident/ticket number)

## Sensitive data rule
Do not store real passwords, personal phone numbers, or real serials in public portfolio files. Use fake data and redact screenshots.
