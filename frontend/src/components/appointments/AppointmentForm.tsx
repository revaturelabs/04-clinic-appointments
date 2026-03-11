import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import {
  Box,
  TextField,
  MenuItem,
  Button,
  CircularProgress,
  Alert,
} from '@mui/material';
import { TIME_SLOTS } from '../../utils/constants';
import { Doctor } from '../../types/appointment.types';

const appointmentSchema = z.object({
  patient_name: z.string().min(1, 'Patient name is required').max(200),
  patient_phone: z.string().min(1, 'Phone number is required').max(20),
  patient_email: z.string().email('Invalid email').optional().or(z.literal('')),
  doctor_id: z.string().min(1, 'Doctor is required'),
  date: z.string().min(1, 'Date is required'),
  time_slot: z.string().min(1, 'Time slot is required'),
  reason: z.string().min(1, 'Reason is required').max(1000),
});

type AppointmentFormData = z.infer<typeof appointmentSchema>;

interface AppointmentFormProps {
  onSubmit: (data: AppointmentFormData) => Promise<void>;
  loading: boolean;
  error: string | null;
  doctors: Doctor[];
}

export default function AppointmentForm({ onSubmit, loading, error, doctors }: AppointmentFormProps) {
  const {
    control,
    handleSubmit,
    formState: { errors },
  } = useForm<AppointmentFormData>({
    resolver: zodResolver(appointmentSchema),
    defaultValues: {
      patient_name: '',
      patient_phone: '',
      patient_email: '',
      doctor_id: '',
      date: '',
      time_slot: '',
      reason: '',
    },
  });

  return (
    <Box component="form" onSubmit={handleSubmit(onSubmit)} sx={{ maxWidth: 600 }}>
      {error && (
        <Alert severity="error" sx={{ mb: 2 }}>
          {error}
        </Alert>
      )}

      <Controller
        name="patient_name"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Patient Name"
            fullWidth
            margin="normal"
            error={!!errors.patient_name}
            helperText={errors.patient_name?.message}
          />
        )}
      />

      <Controller
        name="patient_phone"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Phone Number"
            fullWidth
            margin="normal"
            error={!!errors.patient_phone}
            helperText={errors.patient_phone?.message}
          />
        )}
      />

      <Controller
        name="patient_email"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Email (optional)"
            fullWidth
            margin="normal"
            error={!!errors.patient_email}
            helperText={errors.patient_email?.message}
          />
        )}
      />

      <Controller
        name="doctor_id"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            select
            label="Doctor"
            fullWidth
            margin="normal"
            error={!!errors.doctor_id}
            helperText={errors.doctor_id?.message}
          >
            {doctors.map((d) => (
              <MenuItem key={d._id} value={d._id}>
                {d.name} — {d.specialization}
              </MenuItem>
            ))}
          </TextField>
        )}
      />

      <Controller
        name="date"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Date"
            type="date"
            fullWidth
            margin="normal"
            InputLabelProps={{ shrink: true }}
            error={!!errors.date}
            helperText={errors.date?.message}
          />
        )}
      />

      <Controller
        name="time_slot"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            select
            label="Time Slot"
            fullWidth
            margin="normal"
            error={!!errors.time_slot}
            helperText={errors.time_slot?.message}
          >
            {TIME_SLOTS.map((t) => (
              <MenuItem key={t.value} value={t.value}>
                {t.label}
              </MenuItem>
            ))}
          </TextField>
        )}
      />

      <Controller
        name="reason"
        control={control}
        render={({ field }) => (
          <TextField
            {...field}
            label="Reason for Visit"
            fullWidth
            multiline
            rows={3}
            margin="normal"
            error={!!errors.reason}
            helperText={errors.reason?.message}
          />
        )}
      />

      <Button
        type="submit"
        variant="contained"
        sx={{ mt: 2 }}
        disabled={loading}
        startIcon={loading ? <CircularProgress size={20} /> : null}
      >
        {loading ? 'Booking...' : 'Book Appointment'}
      </Button>
    </Box>
  );
}
