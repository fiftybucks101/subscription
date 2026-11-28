
"use client";

import { useEffect, useState } from "react";

type ApiStatus = "checking" | "online" | "offline";

type HealthResponse = {
  status: string;
  application: string;
};

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ??
  "http://127.0.0.1:8000";

export default function Home() {
  const [apiStatus, setApiStatus] =
    useState<ApiStatus>("checking");

  const [apiMessage, setApiMessage] =
    useState<string>("Checking backend connection...");

  useEffect(() => {
    let cancelled = false;

    async function checkBackend() {
      try {
        const response = await fetch(
          `${API_BASE_URL}/health`
        );

        if (!response.ok) {
          throw new Error("Backend request failed");
        }

        const data: HealthResponse = await response.json();

        if (!cancelled) {
          setApiStatus("online");
          setApiMessage(
            `${data.application} is running.`
          );
        }
      } catch {
        if (!cancelled) {
          setApiStatus("offline");
          setApiMessage(
            "Cannot connect to the backend."
          );
        }
      }
    }

    checkBackend();

    return () => {
      cancelled = true;
    };
  }, []);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-6 p-8">
      <h1 className="text-4xl font-bold">
        Game Hub
      </h1>

      <p className="text-gray-500">
        Project development environment
      </p>

      <div className="rounded-lg border p-6 text-center">
        <h2 className="mb-2 text-xl font-semibold">
          Backend Connection
        </h2>

        <p>
          Status:{" "}
          <span
            className={
              apiStatus === "online"
                ? "font-semibold text-green-600"
                : apiStatus === "offline"
                  ? "font-semibold text-red-600"
                  : "font-semibold"
            }
          >
            {apiStatus.toUpperCase()}
          </span>
        </p>

        <p className="mt-2 text-sm text-gray-500">
          {apiMessage}
        </p>
      </div>
    </main>
  );
}
