import axiosInstance from './axiosInstance';
import { AppointmentCreatePayload, AppointmentUpdatePayload, AppointmentListParams } from '../types/appointment.types';

export const appointmentsApi = {
  create: async (payload: AppointmentCreatePayload) => {
    const response = await axiosInstance.post('/api/v1/appointments', payload);
    return response.data;
  },

  list: async (params: AppointmentListParams) => {
    const response = await axiosInstance.get('/api/v1/appointments', { params });
    return response.data;
  },

  getById: async (id: string) => {
    const response = await axiosInstance.get(`/api/v1/appointments/${id}`);
    return response.data;
  },

  update: async (id: string, payload: AppointmentUpdatePayload) => {
    const response = await axiosInstance.put(`/api/v1/appointments/${id}`, payload);
    return response.data;
  },
};
