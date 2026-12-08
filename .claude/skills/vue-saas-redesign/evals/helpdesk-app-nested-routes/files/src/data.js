export const tickets = Array.from({ length: 14 }, (_, i) => ({
  id: 1040 + i,
  subject: ['Cannot reset password', 'Invoice shows wrong VAT', 'Export to CSV times out', 'SSO login loop', 'Webhook retries failing', 'Need extra seats'][i % 6],
  customer: ['Acme Corp', 'Globex', 'Initech', 'Umbrella', 'Hooli'][i % 5],
  status: ['Open', 'Pending', 'Solved', 'Open', 'Escalated'][i % 5],
  priority: ['High', 'Normal', 'Low', 'Urgent'][i % 4],
  agent: ['Sam Rivera', 'Alex Kim', 'Jordan Lee', 'Unassigned'][i % 4],
  channel: ['Email', 'Chat', 'Phone'][i % 3],
  created: `2026-11-${String(10 + i).padStart(2, '0')}`,
  updated: `2026-11-${String(12 + i).padStart(2, '0')}`,
  sla: `${(i % 5) + 1}h ${(i * 7) % 60}m`
}))

export const customers = ['Acme Corp', 'Globex', 'Initech', 'Umbrella', 'Hooli', 'Stark Industries'].map((name, i) => ({
  name, plan: ['Enterprise', 'Pro', 'Starter'][i % 3], seats: 10 + i * 12, openTickets: (i * 3) % 7, csat: 88 + (i % 4) * 3
}))
