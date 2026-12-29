import { createFileRoute } from "@tanstack/react-router";

import { DomotiqueDashboard } from "@/components/domotique-dashboard";

export const Route = createFileRoute("/dashboard")({
  component: DomotiqueDashboard,
  staticData: { landing: true },
});
