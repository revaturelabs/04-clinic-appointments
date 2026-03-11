import { useState, useEffect, useCallback } from 'react';
import { appointmentsApi } from '../api/appointmentsApi';
import { Appointment, AppointmentListParams, AppointmentCreatePayload, AppointmentUpdatePayload } from '../types/appointment.types';

export function useAppointmentList(params: AppointmentListParams) {
  const [data, setData] = useState<Appointment[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await appointmentsApi.list(params);
      setData(res.data);
      setTotal(res.pagination.total);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch appointments');
    } finally {
      setLoading(false);
    }
  }, [JSON.stringify(params)]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, total, loading, error, refetch: fetch };
}

export function useAppointmentDetail(id: string | undefined) {
  const [data, setData] = useState<Appointment | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetch = useCallback(async () => {
    if (!id) return;
    setLoading(true);
    setError(null);
    try {
      const res = await appointmentsApi.getById(id);
      setData(res.data);
    } catch (err: any) {
      setError(err.message || 'Failed to fetch appointment');
    } finally {
      setLoading(false);
    }
  }, [id]);

  useEffect(() => {
    fetch();
  }, [fetch]);

  return { data, loading, error, refetch: fetch };
}

export function useCreateAppointment() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (payload: AppointmentCreatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await appointmentsApi.create(payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to book appointment');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}

export function useUpdateAppointment() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  const mutate = async (id: string, payload: AppointmentUpdatePayload) => {
    setLoading(true);
    setError(null);
    setSuccess(false);
    try {
      await appointmentsApi.update(id, payload);
      setSuccess(true);
    } catch (err: any) {
      setError(err.message || 'Failed to update appointment');
    } finally {
      setLoading(false);
    }
  };

  return { mutate, loading, error, success };
}
