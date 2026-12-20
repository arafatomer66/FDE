# API keys and webhooks

## Creating an API key

API keys are found in Settings, Developers. Only an Admin can create one. The key is shown once, at creation, and cannot be shown again, so copy it into a secrets manager straight away. Each account can hold up to 10 active keys. Give each key a name that says which system uses it.

## Revoking and rotating keys

Revoke a key in Settings, Developers by selecting Revoke. It stops working within 1 minute. To rotate without downtime, create a new key, move the integration over, then revoke the old one. Keys that have not been used for 180 days are revoked automatically and the admins are emailed a week before.

## Test mode

Every account has a test mode with its own keys, which start with hf_test. Bookings made with a test key are never collected or charged, and they vanish after 30 days. Test mode has fixed tracking references that step through every status, so an integration can be tried from start to finish.

## Rate limits

The API allows 120 requests per minute per key. A request over the limit gets a 429 response with a header saying how many seconds to wait. Bulk endpoints accept up to 100 shipments in a single request and count as one request. If a customer needs a higher limit, the account manager can ask for it on Premium.

## Webhooks

Webhooks send an HTTPS request to the customer's own system whenever a shipment changes status. They are on the Premium plan and are set up in Settings, Developers, Webhooks. The customer enters a URL and ticks the events they want: collected, out for delivery, delivered, delivery attempted, held, and returned.

Each request is signed. The signing secret is shown when the webhook is created, and the customer's system should check the signature header before trusting the content. A request counts as delivered when the customer's system answers with any 2xx status within 10 seconds.

If the answer is anything else, or there is no answer, we try again with growing gaps: after 1 minute, 5 minutes, 30 minutes, 2 hours and 12 hours. After five failed tries the event is dropped and shown as Failed in the webhook log. After 3 days of nothing but failures the webhook is switched off and the admins are emailed. The log keeps the last 14 days of deliveries, and any event in it can be sent again by hand with Resend. The same event may arrive twice, so the customer's system should use the event id to ignore repeats.

## Who to contact about the API

Questions about the API go to the integrations desk, not general support. A support agent who gets one creates a ticket with the tag integrations and tells the customer the desk replies within 1 business day. Do not paste API keys into a ticket, and ask the customer to revoke any key they have sent in one.
