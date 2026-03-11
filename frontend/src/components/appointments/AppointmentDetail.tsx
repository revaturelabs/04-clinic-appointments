import { Box, Typography, Paper, Grid, Divider, Skeleton } from '@mui/material';
import { Appointment } from '../../types/appointment.types';
import StatusChip from '../common/StatusChip';
import ErrorAlert from '../common/ErrorAlert';
import { formatDate, formatTimeSlot } from '../../utils/formatters';

interface AppointmentDetailProps {
  data: Appointment | null;
  loading: boolean;
  error: string | null;
}

export default function AppointmentDetail({ data, loading, error }: AppointmentDetailProps) {
  if (error) return <ErrorAlert message={error} />;
  if (loading) {
    return (
      <Paper sx={{ p: 3 }}>
        {Array.from({ length: 8 }).map((_, i) => (
          <Skeleton key={i} height={40} sx={{ mb: 1 }} />
        ))}
      </Paper>
    );
  }
  if (!data) return null;

  return (
    <Paper sx={{ p: 3 }}>
      <Typography variant="h6" gutterBottom>
        {data.appointment_number}
      </Typography>
      <Divider sx={{ mb: 2 }} />
      <Grid container spacing={2}>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Patient Name
          </Typography>
          <Typography>{data.patient_name}</Typography>
        </Grid>
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Phone
          </Typography>
          <Typography>{data.patient_phone}</Typography>
        </Grid>
        {data.patient_email && (
          <Grid item xs={12} sm={6}>
            <Typography variant="subtitle2" color="text.secondary">
              Email
            </Typography>
            <Typography>{data.patient_email}</Typography>
          </Grid>
        )}
        <Grid item xs={12} sm={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Doctor
          </Typography>
          <Typography>{data.doctor_name}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Date
          </Typography>
          <Typography>{data.date}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Time Slot
          </Typography>
          <Typography>{formatTimeSlot(data.time_slot)}</Typography>
        </Grid>
        <Grid item xs={6} sm={3}>
          <Typography variant="subtitle2" color="text.secondary">
            Status
          </Typography>
          <StatusChip status={data.status} />
        </Grid>
        <Grid item xs={12}>
          <Typography variant="subtitle2" color="text.secondary">
            Reason
          </Typography>
          <Typography sx={{ whiteSpace: 'pre-wrap' }}>{data.reason}</Typography>
        </Grid>
        {data.notes && (
          <Grid item xs={12}>
            <Typography variant="subtitle2" color="text.secondary">
              Notes
            </Typography>
            <Typography sx={{ whiteSpace: 'pre-wrap' }}>{data.notes}</Typography>
          </Grid>
        )}
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Booked By
          </Typography>
          <Typography>{data.created_by_name}</Typography>
        </Grid>
        <Grid item xs={6}>
          <Typography variant="subtitle2" color="text.secondary">
            Booked At
          </Typography>
          <Typography>{formatDate(data.created_at)}</Typography>
        </Grid>
      </Grid>
    </Paper>
  );
}
