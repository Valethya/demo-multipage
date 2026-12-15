import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://demo.atmosferastudio.cl',
  base: '/intersticio',
  trailingSlash: 'always',
  output: 'static',
  outDir: './dist/intersticio',
});
