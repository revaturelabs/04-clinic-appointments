import { Typography, Grid, Card, CardContent } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import { useAppointmentList } from '../hooks/useAppointments';

export default function DashboardPage() {
  const { data, total, loading } = useAppointmentList({ page: 1, limit: 100 });

  const scheduledCount = data.filter((a) => a.status === 'scheduled').length;
  const confirmedCount = data.filter((a) => a.status === 'confirmed').length;
  const completedCount = data.filter((a) => a.status === 'completed').length;
  const noShowCount = data.filter((a) => a.status === 'no_show').length;

  const stats = [
    { label: 'Total Appointments', value: total, color: '#00897b' },
    { label: 'Scheduled', value: scheduledCount, color: '#ed6c02' },
    { label: 'Confirmed', value: confirmedCount, color: '#0288d1' },
    { label: 'Completed', value: completedCount, color: '#2e7d32' },
    { label: 'No Show', value: noShowCount, color: '#d32f2f' },
  ];

  return (
    <>
      <PageHeader title="Dashboard" />
      <Grid container spacing={3}>
        {stats.map((stat) => (
          <Grid item xs={12} sm={6} md={3} key={stat.label}>
            <Card>
              <CardContent>
                <Typography variant="subtitle2" color="text.secondary">
                  {stat.label}
                </Typography>
                <Typography variant="h4" sx={{ color: stat.color, mt: 1 }}>
                  {loading ? '...' : stat.value}
                </Typography>
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>
    </>
  );
}
