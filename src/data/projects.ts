import { getCollection } from 'astro:content';
import entries from './projects.json';

// El orden editorial del archivo rige la retícula y el recorrido entre fichas.
export async function getProjects() {
  const projects = await getCollection('projects');
  const order = entries.map(entry => entry.id);
  return projects.sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id));
}

export const projectUrl = (id: string) => import.meta.env.BASE_URL + 'proyectos/' + id + '/';
