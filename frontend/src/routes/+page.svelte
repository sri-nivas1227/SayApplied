<script lang="ts">
	import { resolve } from '$app/paths';
	import { transcribeAudio, extractJobFields, createJob } from '$lib/api';

	type RecordingState = 'idle' | 'recording' | 'transcribing' | 'parsing';

	let recordingState = $state<RecordingState>('idle');
	let draft = $state<{
		company: string;
		role: string;
		date_applied: string;
		status: string;
	} | null>(null);
	let saving = $state(false);
	let error = $state('');
	let saved = $state(false);

	let mediaRecorder: MediaRecorder | null = null;
	let chunks: BlobPart[] = [];

	async function startRecording() {
		error = '';
		saved = false;
		draft = null;
		try {
			const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
			chunks = [];
			mediaRecorder = new MediaRecorder(stream);
			mediaRecorder.ondataavailable = (e) => {
				if (e.data.size > 0) chunks.push(e.data);
			};
			mediaRecorder.onstop = () => {
				stream.getTracks().forEach((t) => t.stop());
				const blob = new Blob(chunks, { type: 'audio/webm' });
				processRecording(blob);
			};
			mediaRecorder.start();
			recordingState = 'recording';
		} catch {
			error = 'Could not access the microphone. Check browser permissions.';
		}
	}

	function stopRecording() {
		mediaRecorder?.stop();
	}

	async function processRecording(blob: Blob) {
		recordingState = 'transcribing';
		try {
			const text = await transcribeAudio(blob);
			recordingState = 'parsing';
			const result = await extractJobFields(text);
			draft = {
				company: result.company ?? '',
				role: result.role ?? '',
				date_applied: result.date_applied,
				status: result.status
			};
		} catch {
			error = 'Could not process the recording. Try again.';
		} finally {
			recordingState = 'idle';
		}
	}

	async function save() {
		if (!draft) return;
		error = '';
		saving = true;
		try {
			await createJob(draft);
			saved = true;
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
		Say something like "I applied for a Backend Engineer role at Stripe today."
	</p>

	<button
		onclick={recordingState === 'recording' ? stopRecording : startRecording}
		disabled={recordingState === 'transcribing' || recordingState === 'parsing'}
		class="mt-4 rounded px-4 py-2 text-white disabled:opacity-50"
		class:bg-red-600={recordingState === 'recording'}
		class:bg-blue-600={recordingState !== 'recording'}
	>
		{#if recordingState === 'recording'}
			Stop recording
		{:else if recordingState === 'transcribing'}
			Transcribing...
		{:else if recordingState === 'parsing'}
			Parsing...
		{:else}
			Record
		{/if}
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
