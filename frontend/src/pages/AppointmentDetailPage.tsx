import { useParams } from 'react-router-dom';
import PageHeader from '../components/layout/PageHeader';
import AppointmentDetail from '../components/appointments/AppointmentDetail';
import { useAppointmentDetail } from '../hooks/useAppointments';

export default function AppointmentDetailPage() {
  const { id } = useParams<{ id: string }>();
  const { data, loading, error } = useAppointmentDetail(id);

  return (
    <>
      <PageHeader title="Appointment Details" />
      <AppointmentDetail data={data} loading={loading} error={error} />
    </>
  );
}
