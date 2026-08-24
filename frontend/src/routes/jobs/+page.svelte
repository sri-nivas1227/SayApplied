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

<main class="mx-auto max-w-2xl p-6">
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
	{:else if jobs.length === 0}
		<p class="mt-4 text-sm text-gray-500">
			No jobs logged yet. <a href={resolve('/')} class="underline">Log one</a>
		</p>
	{:else}
		<table class="mt-4 w-full border-collapse text-left text-sm">
			<thead>
				<tr class="border-b border-gray-300">
					<th class="py-2">Date</th>
					<th class="py-2">Company</th>
					<th class="py-2">Role</th>
					<th class="py-2">Status</th>
				</tr>
			</thead>
			<tbody>
				{#each jobs as job (job.id)}
					<tr class="border-b border-gray-100">
						<td class="py-2">{job.date_applied}</td>
						<td class="py-2">{job.company}</td>
						<td class="py-2">{job.role}</td>
						<td class="py-2">{job.status}</td>
					</tr>
				{/each}
			</tbody>
		</table>
	{/if}

	<p class="mt-6 text-sm"><a href={resolve('/')} class="underline">Log another</a></p>
</main>
