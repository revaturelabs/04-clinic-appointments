import { useNavigate } from 'react-router-dom';
import { Snackbar, Alert } from '@mui/material';
import PageHeader from '../components/layout/PageHeader';
import AppointmentForm from '../components/appointments/AppointmentForm';
import { useCreateAppointment } from '../hooks/useAppointments';
import { useDoctorList } from '../hooks/useDoctors';

export default function BookAppointmentPage() {
  const navigate = useNavigate();
  const { mutate, loading, error, success } = useCreateAppointment();
  const { data: doctors } = useDoctorList();

  const handleSubmit = async (data: any) => {
    const payload = { ...data };
    if (!payload.patient_email) {
      delete payload.patient_email;
    }
    await mutate(payload);
  };

  return (
    <>
      <PageHeader title="Book Appointment" />
      <AppointmentForm
        onSubmit={handleSubmit}
        loading={loading}
        error={error}
        doctors={doctors}
      />
      <Snackbar
        open={success}
        autoHideDuration={2000}
        onClose={() => navigate('/appointments')}
      >
        <Alert severity="success" variant="filled">
          Appointment booked successfully!
        </Alert>
      </Snackbar>
    </>
  );
}
