import { defineCollection, z } from 'astro:content';
import { file } from 'astro/loaders';

export const collections = {
  projects: defineCollection({
    loader: file('src/data/projects.json'),
    schema: ({ image }) => z.object({
      title: z.string(),
      category: z.string(),
      image: image(),
      alt: z.string(),
      headline: z.string(),
      description: z.string(),
      area: z.string().optional(),
      year: z.number().optional(),
      cover: z.object({ image: image(), alt: z.string() }).optional(),
      gallery: z.array(z.object({ image: image(), alt: z.string() })).default([]),
    }),
  }),
};
