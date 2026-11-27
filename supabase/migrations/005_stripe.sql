-- Stripe's ids for a family's payment, saved when they pay, so a later refund or an ended
-- subscription can be matched back to them and turn access off again.
alter table users add column if not exists stripe_customer text;
alter table users add column if not exists stripe_payment_intent text;
alter table users add column if not exists stripe_subscription text;
create index if not exists users_stripe_payment_intent on users (stripe_payment_intent) where stripe_payment_intent is not null;
create index if not exists users_stripe_subscription on users (stripe_subscription) where stripe_subscription is not null;
