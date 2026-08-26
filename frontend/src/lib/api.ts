const API_BASE = 'http://localhost:8000';

export type ExtractResult = {
	company: string | null;
	role: string | null;
	date_applied: string;
	status: string;
};

export type Job = ExtractResult & {
	id: string;
	source: string | null;
	notes: string | null;
};

export async function transcribeAudio(blob: Blob): Promise<string> {
	const form = new FormData();
	form.append('file', blob, 'recording.webm');
	const res = await fetch(`${API_BASE}/transcribe`, {
		method: 'POST',
		body: form
	});
	if (!res.ok) throw new Error(`transcribe failed: ${res.status}`);
	const data = await res.json();
	return data.text;
}

export async function extractJobFields(text: string): Promise<ExtractResult> {
	const res = await fetch(`${API_BASE}/extract`, {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify({ text })
	});
	if (!res.ok) throw new Error(`extract failed: ${res.status}`);
	return res.json();
}

export async function createJob(job: {
	company: string;
	role: string;
	date_applied: string;
	status: string;
	source?: string | null;
	notes?: string | null;
}): Promise<Job> {
	const res = await fetch(`${API_BASE}/jobs`, {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(job)
	});
	if (!res.ok) throw new Error(`create job failed: ${res.status}`);
	return res.json();
}

export async function listJobs(dateFrom?: string, dateTo?: string): Promise<Job[]> {
	const params = new URLSearchParams();
	if (dateFrom) params.set('date_from', dateFrom);
	if (dateTo) params.set('date_to', dateTo);
	const query = params.toString();
	const res = await fetch(`${API_BASE}/jobs${query ? `?${query}` : ''}`);
	if (!res.ok) throw new Error(`list jobs failed: ${res.status}`);
	return res.json();
}
