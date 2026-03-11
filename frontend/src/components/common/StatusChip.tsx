import { Chip } from '@mui/material';

const statusColorMap: Record<string, 'warning' | 'info' | 'success' | 'default' | 'error'> = {
  scheduled: 'warning',
  confirmed: 'info',
  completed: 'success',
  cancelled: 'error',
  no_show: 'error',
};

interface StatusChipProps {
  status: string;
}

export default function StatusChip({ status }: StatusChipProps) {
  const color = statusColorMap[status] || 'default';
  const label = status
    .split('_')
    .map((w) => w.charAt(0).toUpperCase() + w.slice(1))
    .join(' ');

  return <Chip label={label} color={color} size="small" />;
}
