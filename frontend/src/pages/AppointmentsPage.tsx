import { useState } from 'react';
import {
  Box,
  TextField,
  MenuItem,
  InputAdornment,
} from '@mui/material';
import SearchIcon from '@mui/icons-material/Search';
import PageHeader from '../components/layout/PageHeader';
import AppointmentList from '../components/appointments/AppointmentList';
import { useAppointmentList } from '../hooks/useAppointments';
import { useDoctorList } from '../hooks/useDoctors';
import { APPOINTMENT_STATUSES } from '../utils/constants';

export default function AppointmentsPage() {
  const [page, setPage] = useState(1);
  const [limit, setLimit] = useState(10);
  const [status, setStatus] = useState('');
  const [doctorId, setDoctorId] = useState('');
  const [date, setDate] = useState('');
  const [search, setSearch] = useState('');

  const { data: doctors } = useDoctorList();

  const { data, total, loading, error } = useAppointmentList({
    page,
    limit,
    status: status || undefined,
    doctor_id: doctorId || undefined,
    date: date || undefined,
    search: search || undefined,
  });

  return (
    <>
      <PageHeader title="Appointments" actionLabel="Book Appointment" actionPath="/appointments/new" />
      <Box sx={{ display: 'flex', gap: 2, mb: 2, flexWrap: 'wrap' }}>
        <TextField
          size="small"
          placeholder="Search patients..."
          value={search}
          onChange={(e) => { setSearch(e.target.value); setPage(1); }}
          InputProps={{
            startAdornment: (
              <InputAdornment position="start">
                <SearchIcon />
              </InputAdornment>
            ),
          }}
          sx={{ minWidth: 250 }}
        />
        <TextField
          select
          size="small"
          label="Status"
          value={status}
          onChange={(e) => { setStatus(e.target.value); setPage(1); }}
          sx={{ minWidth: 150 }}
        >
          <MenuItem value="">All</MenuItem>
          {APPOINTMENT_STATUSES.map((s) => (
            <MenuItem key={s.value} value={s.value}>
              {s.label}
            </MenuItem>
          ))}
        </TextField>
        <TextField
          select
          size="small"
          label="Doctor"
          value={doctorId}
          onChange={(e) => { setDoctorId(e.target.value); setPage(1); }}
          sx={{ minWidth: 200 }}
        >
          <MenuItem value="">All Doctors</MenuItem>
          {doctors.map((d) => (
            <MenuItem key={d._id} value={d._id}>
              {d.name}
            </MenuItem>
          ))}
        </TextField>
        <TextField
          size="small"
          label="Date"
          type="date"
          value={date}
          onChange={(e) => { setDate(e.target.value); setPage(1); }}
          InputLabelProps={{ shrink: true }}
          sx={{ minWidth: 160 }}
        />
      </Box>
      <AppointmentList
        data={data}
        total={total}
        page={page}
        limit={limit}
        loading={loading}
        error={error}
        onPageChange={setPage}
        onLimitChange={(l) => { setLimit(l); setPage(1); }}
      />
    </>
  );
}
