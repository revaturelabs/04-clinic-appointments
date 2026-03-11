import axiosInstance from './axiosInstance';

export const doctorsApi = {
  list: async () => {
    const response = await axiosInstance.get('/api/v1/doctors');
    return response.data;
  },
};
