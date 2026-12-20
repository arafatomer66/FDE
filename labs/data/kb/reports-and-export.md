# Scheduled reports and CSV export

## Exporting shipments

Scheduled reports and CSV export are included in both plans. To export, open Shipments, set the filters and select Export CSV. The file contains one row per parcel with reference, dates, addresses, status, weight and price. An export is limited to 50,000 rows. For more, narrow the date range and export in parts.

## Scheduling a report

A report is scheduled in Reports, Scheduled. Pick a saved filter, the frequency (daily, weekly or monthly) and up to 10 email recipients. Reports are sent at 06:00 account time. Recipients do not need a portal login, so check the list when someone leaves the company.

## The standard reports

Four reports come ready made: Shipments by status, Delivery performance against the estimated day, Spend by destination, and Exceptions, which lists every failed collection, failed delivery and held parcel. Each one can be filtered by date and saved under a new name. Custom columns are not available.

## Column and date formats

Dates in exports use the format year, month, day with hyphens, and times are in the account's time zone. Money columns use a full stop as the decimal mark with no currency symbol, and the currency is in its own column. The file is UTF-8, comma separated, with a header row.

## Why a report is missing

A scheduled report is not sent when it has zero rows, unless Send empty reports is ticked on the schedule. If a report was expected and has rows, look in the spam folder and then at Reports, Scheduled, History, which shows each send and whether the email was accepted by the recipient's mail server.

## Report data freshness

Report data is refreshed every 15 minutes. A shipment booked a moment ago may not be in an export yet. Invoice figures in the Spend report are final only after the invoice for that month has been issued, so mid month figures can still change through reweigh surcharges.
