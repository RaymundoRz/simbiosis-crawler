import { z } from 'zod';

export const InputSchema = z.object({
  licenseNumber: z.string().min(1)
});

export type Input = z.infer<typeof InputSchema>;
