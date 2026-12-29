import { queryOptions, useQuery } from "@tanstack/react-query";

import { domotiqueDashboard } from "@/api/generated/sdk.gen";
import type { DeviceResponse } from "@/api/generated/types.gen";
import { unwrap } from "@/api/unwrap";

const dashboardQuery = queryOptions({
  queryKey: ["domotique-dashboard"],
  queryFn: () => unwrap(domotiqueDashboard({ throwOnError: true })),
});

const number = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 1 });

const present = (value: number | null | undefined): value is number =>
  value !== null && value !== undefined;

const Metric = ({ label, value }: { label: string; value: string }) => (
  <div>
    <dt className="text-xs text-slate-500">{label}</dt>
    <dd className="font-medium text-slate-900">{value}</dd>
  </div>
);

const DeviceCard = ({ device }: { device: DeviceResponse }) => (
  <article className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
    <div className="flex items-start justify-between gap-4">
      <div>
        <h3 className="font-semibold text-slate-950">{device.name}</h3>
        <p className="mt-1 text-sm text-slate-500">
          {device.brand} · {device.device_type}
        </p>
      </div>
      <span className="rounded-full bg-emerald-50 px-3 py-1 text-xs font-medium text-emerald-700">
        {device.status}
      </span>
    </div>
    <dl className="mt-4 grid grid-cols-2 gap-3 text-sm">
      {present(device.temperature_c) && (
        <Metric label="Température" value={`${number.format(device.temperature_c)} °C`} />
      )}
      {present(device.humidity_pct) && (
        <Metric label="Humidité" value={`${number.format(device.humidity_pct)} %`} />
      )}
      {present(device.power_w) && (
        <Metric label="Puissance" value={`${number.format(device.power_w)} W`} />
      )}
      {present(device.energy_kwh) && (
        <Metric label="Consommation" value={`${number.format(device.energy_kwh)} kWh`} />
      )}
    </dl>
  </article>
);

export const DomotiqueDashboard = () => {
  const { data, isPending, error, refetch, isFetching } = useQuery(dashboardQuery);

  if (isPending) {
    return (
      <main className="mx-auto max-w-6xl p-8">
        <h1 className="text-2xl font-semibold">Domotique Maison</h1>
        <p className="mt-4 text-slate-600">Chargement des données de démonstration…</p>
      </main>
    );
  }

  if (error) {
    return (
      <main className="mx-auto max-w-6xl p-8">
        <h1 className="text-2xl font-semibold">Domotique Maison</h1>
        <p className="mt-4 text-red-700">Impossible de charger les données : {error.message}</p>
        <button
          type="button"
          className="mt-4 rounded-lg bg-slate-900 px-4 py-2 text-white"
          onClick={() => void refetch()}
          disabled={isFetching}
        >
          Réessayer
        </button>
      </main>
    );
  }

  const devices = data.devices;
  const temperatures = devices.flatMap((device) =>
    present(device.temperature_c) ? [device.temperature_c] : []
  );
  const averageTemperature = temperatures.length
    ? temperatures.reduce((total, value) => total + value, 0) / temperatures.length
    : null;
  const energy = devices.reduce(
    (total, device) => total + (present(device.energy_kwh) ? device.energy_kwh : 0),
    0
  );
  const brands = new Set(devices.map((device) => device.brand)).size;
  const rooms = [...new Set(devices.map((device) => device.room))].sort((a, b) =>
    a.localeCompare(b, "fr")
  );

  return (
    <main className="mx-auto max-w-6xl space-y-8 p-6 sm:p-8">
      <header className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
        <div>
          <p className="text-sm font-medium text-indigo-600">Maquette domotique</p>
          <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-950">
            Domotique Maison
          </h1>
          <p className="mt-2 text-slate-600">
            Vue d’ensemble de vos équipements IKEA, Leroy Merlin et Tado.
          </p>
        </div>
        <span className="w-fit rounded-full bg-amber-100 px-3 py-1 text-sm font-medium text-amber-800">
          Données simulées
        </span>
      </header>

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4" aria-label="Indicateurs">
        <div className="rounded-2xl bg-slate-900 p-5 text-white">
          <p className="text-sm text-slate-300">Équipements</p>
          <p className="mt-2 text-3xl font-semibold">{devices.length}</p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5">
          <p className="text-sm text-slate-500">Température moyenne</p>
          <p className="mt-2 text-3xl font-semibold text-slate-950">
            {averageTemperature === null ? "—" : `${number.format(averageTemperature)} °C`}
          </p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5">
          <p className="text-sm text-slate-500">Consommation totale</p>
          <p className="mt-2 text-3xl font-semibold text-slate-950">
            {number.format(energy)} kWh
          </p>
        </div>
        <div className="rounded-2xl border border-slate-200 bg-white p-5">
          <p className="text-sm text-slate-500">Marques</p>
          <p className="mt-2 text-3xl font-semibold text-slate-950">{brands}</p>
        </div>
      </section>

      <div className="space-y-8">
        {rooms.map((room) => (
          <section key={room} aria-labelledby={`room-${room}`}>
            <h2 id={`room-${room}`} className="mb-4 text-xl font-semibold text-slate-900">
              {room}
            </h2>
            <div className="grid gap-4 md:grid-cols-2">
              {devices
                .filter((device) => device.room === room)
                .map((device) => <DeviceCard key={device.id} device={device} />)}
            </div>
          </section>
        ))}
      </div>

      <footer className="rounded-2xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
        Cette maquette ne se connecte à aucun équipement réel et ne permet aucune commande.
      </footer>
    </main>
  );
};
