import http from 'k6/http';
import { check } from 'k6';

export let options = {
  vus: 20,
  duration: '1m',
};

export default function () {
  const payload = JSON.stringify({
    user_id: '00000000-0000-0000-0000-000000000001',
    trip_id: '00000000-0000-0000-0000-000000000010',
    price_cents: 1000
  });
  const params = { headers: { 'Content-Type': 'application/json' } };
  let res = http.post('http://localhost:8000/api/v1/bookings', payload, params);
  check(res, { 'status is 201 or 409': (r) => r.status === 201 || r.status === 409 });
}
