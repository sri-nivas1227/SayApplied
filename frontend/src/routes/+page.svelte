<script lang="ts">
	import { resolve } from '$app/paths';
	import { extractJobFields, createJob } from '$lib/api';

	let text = $state('');
	let draft = $state<{
		company: string;
		role: string;
		date_applied: string;
		status: string;
	} | null>(null);
	let parsing = $state(false);
	let saving = $state(false);
	let error = $state('');
	let saved = $state(false);

	async function parse() {
		error = '';
		saved = false;
		if (!text.trim()) return;
		parsing = true;
		try {
			const result = await extractJobFields(text);
			draft = {
				company: result.company ?? '',
				role: result.role ?? '',
				date_applied: result.date_applied,
				status: result.status
			};
		} catch {
			error = 'Could not parse that. Try again or fill the form manually below.';
			draft = {
				company: '',
				role: '',
				date_applied: new Date().toISOString().slice(0, 10),
				status: 'applied'
			};
		} finally {
			parsing = false;
		}
	}

	async function save() {
		if (!draft) return;
		error = '';
		saving = true;
		try {
			await createJob(draft);
			saved = true;
			text = '';
			draft = null;
		} catch {
			error = 'Could not save. Is the backend running on localhost:8000?';
		} finally {
			saving = false;
		}
	}
</script>

<main class="mx-auto max-w-lg p-6">
	<h1 class="text-2xl font-semibold">Log a job application</h1>
	<p class="mt-1 text-sm text-gray-500">
		Voice recording isn't wired up yet -- type the sentence you'd say out loud instead.
	</p>

	<textarea
		bind:value={text}
		placeholder="I applied for a Backend Engineer role at Stripe today"
		class="mt-4 w-full rounded border border-gray-300 p-3"
		rows="3"></textarea>

	<button
		onclick={parse}
		disabled={parsing || !text.trim()}
		class="mt-3 rounded bg-blue-600 px-4 py-2 text-white disabled:opacity-50"
	>
		{parsing ? 'Parsing...' : 'Parse'}
	</button>

	{#if error}
		<p class="mt-3 text-sm text-red-600">{error}</p>
	{/if}

	{#if saved}
		<p class="mt-3 text-sm text-green-600">
			Saved. <a href={resolve('/jobs')} class="underline">View jobs</a>
		</p>
	{/if}

	{#if draft}
		<div class="mt-6 space-y-3 rounded border border-gray-200 p-4">
			<h2 class="font-medium">Confirm before saving</h2>

			<label class="block text-sm">
				Company
				<input bind:value={draft.company} class="mt-1 w-full rounded border border-gray-300 p-2" />
			</label>

			<label class="block text-sm">
				Role
				<input bind:value={draft.role} class="mt-1 w-full rounded border border-gray-300 p-2" />
			</label>

			<label class="block text-sm">
				Date applied
				<input
					type="date"
					bind:value={draft.date_applied}
					class="mt-1 w-full rounded border border-gray-300 p-2"
				/>
			</label>

			<label class="block text-sm">
				Status
				<select bind:value={draft.status} class="mt-1 w-full rounded border border-gray-300 p-2">
					<option value="applied">Applied</option>
					<option value="interview">Interview</option>
					<option value="offer">Offer</option>
					<option value="rejected">Rejected</option>
				</select>
			</label>

			<button
				onclick={save}
				disabled={saving || !draft.company || !draft.role}
				class="rounded bg-green-600 px-4 py-2 text-white disabled:opacity-50"
			>
				{saving ? 'Saving...' : 'Save'}
			</button>
		</div>
	{/if}

	<p class="mt-8 text-sm">
		<a href={resolve('/jobs')} class="underline">View saved jobs</a>
	</p>
</main>
