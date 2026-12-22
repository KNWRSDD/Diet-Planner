/// <reference types="vite/client" />

interface ImportMetaEnv {
    readonly VITE_API_URL: string;
    // ... other VITE_ env vars you can add here
}

interface ImportMeta {
    readonly env: ImportMetaEnv;
}