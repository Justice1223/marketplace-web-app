## Developing

This is because the production build runs on a standalone node server which requires a sveltekit to node adapter to function.

Once you've created a project and installed dependencies with `npm install` (or `pnpm install` or `yarn`), start a development server:

```bash
npm run dev

# or start the server and open the app in a new browser tab
npm run dev -- --open
```

If you wish to build the production version of the application on your local machine, you must additionally run:
```bash
npm i -D @sveltejs/adapter-node
```

## Building

To create a production version of your app:

```bash
npm run build
```

You can preview the production build with `npm run preview`.

> To deploy your app, you may need to install an [adapter](https://svelte.dev/docs/kit/adapters) for your target environment.
