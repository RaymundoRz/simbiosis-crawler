import { z } from 'zod';

export const SimbiosisOutputSchema = z.object({
  success: z.boolean(),
});

export type SimbiosisOutputSchemaDto = z.infer<typeof SimbiosisOutputSchema>;