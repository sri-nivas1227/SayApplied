<script lang="ts">
	import { onMount } from 'svelte';
	import { resolve } from '$app/paths';
	import { listJobs, type Job } from '$lib/api';

	let jobs = $state<Job[]>([]);
	let dateFrom = $state('');
	let dateTo = $state('');
	let loading = $state(true);
	let error = $state('');

	async function load() {
		loading = true;
		error = '';
		try {
			jobs = await listJobs(dateFrom || undefined, dateTo || undefined);
		} catch {
			error = 'Could not load jobs. Is the backend running on localhost:8000?';
		} finally {
			loading = false;
		}
	}

	onMount(load);
</script>

<main class="mx-auto max-w-4xl p-6">
	<h1 class="text-2xl font-semibold">Jobs</h1>

	<div class="mt-4 flex items-end gap-3">
		<label class="text-sm">
			From
			<input
				type="date"
				bind:value={dateFrom}
				class="mt-1 block rounded border border-gray-300 p-2"
			/>
		</label>
		<label class="text-sm">
			To
			<input
				type="date"
				bind:value={dateTo}
				class="mt-1 block rounded border border-gray-300 p-2"
			/>
		</label>
		<button onclick={load} class="rounded bg-blue-600 px-4 py-2 text-white">Filter</button>
	</div>

	{#if error}
		<p class="mt-4 text-sm text-red-600">{error}</p>
	{:else if loading}
		<p class="mt-4 text-sm text-gray-500">Loading...</p>
	{:else}
		<div class="mt-6 grid grid-cols-1 gap-4 sm:grid-cols-2 md:grid-cols-3">
			<a
				href={resolve('/')}
				class="flex min-h-[9rem] flex-col items-center justify-center gap-2 rounded-lg border border-dashed border-gray-300 p-4 text-gray-500 hover:border-gray-400 hover:text-gray-700"
			>
				<span
					class="flex h-9 w-9 items-center justify-center rounded-full bg-gray-100 text-xl leading-none"
				>
					+
				</span>
				<span class="text-sm font-medium">Add Application</span>
			</a>

			{#each jobs as job (job.id)}
				<div class="min-h-[9rem] rounded-lg border border-gray-200 p-4 shadow-sm">
					<h2 class="text-center text-lg font-semibold">{job.company}</h2>

					<p class="mt-3 text-xs text-gray-500">Role</p>
					<p class="text-sm">{job.role}</p>

					<p class="mt-3 text-xs text-gray-500">Date Applied</p>
					<p class="text-sm">{job.date_applied}</p>

					<span
						class="mt-3 inline-block rounded-full bg-gray-100 px-2 py-0.5 text-xs text-gray-600"
					>
						{job.status}
					</span>
				</div>
			{/each}
		</div>
	{/if}
</main>
