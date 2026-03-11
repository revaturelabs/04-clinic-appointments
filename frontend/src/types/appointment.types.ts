export interface Appointment {
  _id: string;
  appointment_number: string;
  patient_name: string;
  patient_phone: string;
  patient_email: string | null;
  doctor_id: string;
  doctor_name: string;
  date: string;
  time_slot: string;
  reason: string;
  status: string;
  notes: string | null;
  created_by: string;
  created_by_name: string;
  version: number;
  created_at: string;
  updated_at: string;
}

export interface Doctor {
  _id: string;
  name: string;
  specialization: string;
  phone: string;
  email: string;
}

export interface AppointmentCreatePayload {
  patient_name: string;
  patient_phone: string;
  patient_email?: string;
  doctor_id: string;
  date: string;
  time_slot: string;
  reason: string;
}

export interface AppointmentUpdatePayload {
  patient_name?: string;
  patient_phone?: string;
  patient_email?: string;
  doctor_id?: string;
  date?: string;
  time_slot?: string;
  reason?: string;
  status?: string;
  notes?: string;
  version: number;
}

export interface AppointmentListParams {
  page?: number;
  limit?: number;
  status?: string;
  doctor_id?: string;
  date?: string;
  search?: string;
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    total: number;
    page: number;
    limit: number;
  };
}

export interface ApiResponse<T> {
  success: boolean;
  data: T;
  message: string;
}
