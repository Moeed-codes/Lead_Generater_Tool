"use client";

import { useEffect, useState } from "react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle, CardFooter } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Badge } from "@/components/ui/badge";
import Link from "next/link";
import {
  Search,
  MapPin,
  Store,
  Loader2,
  ArrowRight,
  Sparkles,
  CheckCircle2,
  AlertCircle,
  ExternalLink,
  Star,
  Eye,
} from "lucide-react";
import { API_URL } from "@/lib/config";

type JobLead = {
  id: number;
  business_name: string;
  status: string;
  priority: string | null;
  score: number | null;
  address: string | null;
  city: string | null;
  phone: string | null;
  website: string | null;
  rating: number | null;
  review_count: number | null;
};

type JobStatus = {
  job_id: number;
  niche: string;
  location: string;
  status: string;
  total_found: number;
  analyzed: number;
  qualified: number;
  leads: JobLead[];
};

const priorityVariant = (p: string | null): "destructive" | "default" | "secondary" => {
  if (p === 'HOT') return 'destructive';
  if (p === 'HIGH') return 'default';
  return 'secondary';
};

export default function SearchPage() {
  const [niche, setNiche] = useState("");
  const [location, setLocation] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [jobId, setJobId] = useState<number | null>(null);
  const [job, setJob] = useState<JobStatus | null>(null);

  useEffect(() => {
    if (jobId == null) return;
    let stopped = false;
    let intervalId: ReturnType<typeof setInterval> | null = null;

    const poll = async () => {
      try {
        const res = await fetch(`${API_URL}/api/leads/jobs/${jobId}`, { cache: "no-store" });
        if (!res.ok) throw new Error("Job fetch failed");
        const data: JobStatus = await res.json();
        if (stopped) return;
        setJob(data);
        if (data.status === "COMPLETED" || data.status === "FAILED") {
          if (intervalId) clearInterval(intervalId);
        }
      } catch (err) {
        console.error("Could not poll job status", err);
      }
    };

    poll();
    intervalId = setInterval(poll, 3000);
    return () => {
      stopped = true;
      if (intervalId) clearInterval(intervalId);
    };
  }, [jobId]);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    setJob(null);
    try {
      const res = await fetch(`${API_URL}/api/leads/search`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ niche, location, max_results: 20 })
      });
      const data = await res.json();
      if (res.ok) {
        setJobId(data.job_id);
      } else {
        setError(data.detail || "Failed to start the search. Please try again.");
      }
    } catch (err) {
      console.error(err);
      setError("Could not reach the search service. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  const isRunning = job ? job.status === "RUNNING" : false;
  const isComplete = job ? job.status === "COMPLETED" : false;
  const isFailed = job ? job.status === "FAILED" : false;

  return (
    <div className="max-w-5xl mx-auto mt-6 space-y-6">
      <div className="text-center space-y-2">
        <div className="inline-flex items-center gap-2 rounded-full border border-primary/20 bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
          <Sparkles className="w-3.5 h-3.5" />
          AI-Powered Discovery
        </div>
        <h1 className="text-4xl font-bold tracking-tight">Find High-Value Leads</h1>
        <p className="text-muted-foreground">Enter a business type and city to discover, analyze, and AI-score prospects automatically.</p>
      </div>

      <Card className="overflow-hidden">
        <CardHeader className="bg-gradient-to-br from-primary/5 via-transparent to-transparent border-b">
          <CardTitle className="flex items-center gap-2">
            <Search className="w-5 h-5 text-primary" />
            Lead Discovery Form
          </CardTitle>
          <CardDescription>Results appear live below as businesses are discovered and scored.</CardDescription>
        </CardHeader>
        <form onSubmit={handleSearch}>
          <CardContent className="space-y-5 pt-6">
            <div className="space-y-2">
              <Label htmlFor="niche" className="flex items-center gap-2">
                <Store className="w-4 h-4 text-muted-foreground" />
                Niche / Business Type
              </Label>
              <Input
                id="niche"
                placeholder="e.g. Dental Clinics"
                value={niche}
                onChange={(e) => setNiche(e.target.value)}
                required
                className="h-10"
              />
              <p className="text-xs text-muted-foreground">What kind of businesses are you targeting?</p>
            </div>
            <div className="space-y-2">
              <Label htmlFor="location" className="flex items-center gap-2">
                <MapPin className="w-4 h-4 text-muted-foreground" />
                City, State / Location
              </Label>
              <Input
                id="location"
                placeholder="e.g. Houston, Texas"
                value={location}
                onChange={(e) => setLocation(e.target.value)}
                required
                className="h-10"
              />
              <p className="text-xs text-muted-foreground">Where should we search for these businesses?</p>
            </div>
            {error && (
              <div className="flex items-center gap-2 p-3 rounded-lg border border-red-500/20 bg-red-500/5 text-red-500 text-sm">
                <AlertCircle className="w-4 h-4 shrink-0" />
                {error}
              </div>
            )}
          </CardContent>
          <CardFooter className="flex flex-col items-stretch space-y-4 pt-4">
            <Button type="submit" disabled={loading || isRunning} className="w-full h-11 text-base gap-2">
              {loading || isRunning ? (
                <>
                  <Loader2 className="w-4 h-4 animate-spin" />
                  Searching & Scoring...
                </>
              ) : (
                <>
                  Find High-Value Leads
                  <ArrowRight className="w-4 h-4" />
                </>
              )}
            </Button>
          </CardFooter>
        </form>
      </Card>

      {jobId != null && !job && (
        <Card>
          <CardContent className="flex items-center justify-center gap-3 py-8 text-muted-foreground">
            <Loader2 className="w-5 h-5 animate-spin text-primary" />
            Starting search job #{jobId}...
          </CardContent>
        </Card>
      )}

      {job && (
        <Card className={isComplete ? "border-emerald-500/30" : isFailed ? "border-red-500/30" : ""}>
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-lg">
              {isRunning && <Loader2 className="w-5 h-5 animate-spin text-primary" />}
              {isComplete && <CheckCircle2 className="w-5 h-5 text-emerald-500" />}
              {isFailed && <AlertCircle className="w-5 h-5 text-red-500" />}
              Search: {job.niche} in {job.location}
            </CardTitle>
            <CardDescription>
              {isRunning && (
                <>
                  Generating your leads now — analyzed {job.analyzed} of {job.total_found} businesses so far. New leads appear below as they are scored.
                </>
              )}
              {isComplete && (
                <span className="text-emerald-600">
                  Done! {job.leads.length} lead{job.leads.length !== 1 ? "s" : ""} generated for this search.
                </span>
              )}
              {isFailed && <span className="text-red-500">This search failed. Check the backend logs or try again.</span>}
            </CardDescription>
          </CardHeader>
          {isComplete && job.leads.length > 0 && (
            <CardContent className="space-y-3">
              <div className="flex items-center justify-between">
                <p className="text-sm font-medium text-muted-foreground">Generated Leads</p>
                <Link href="/leads" className="text-sm font-medium text-primary underline underline-offset-4">
                  Open Leads CRM →
                </Link>
              </div>
              <div className="grid gap-3 md:grid-cols-2">
                {job.leads.map((lead) => (
                  <div key={lead.id} className="rounded-lg border bg-card p-4 space-y-2">
                    <div className="flex items-start justify-between gap-2">
                      <div className="min-w-0">
                        <p className="font-semibold truncate">{lead.business_name}</p>
                        {lead.address && (
                          <p className="text-xs text-muted-foreground flex items-center gap-1 mt-0.5">
                            <MapPin className="w-3 h-3 shrink-0" />
                            <span className="truncate">{lead.address}</span>
                          </p>
                        )}
                      </div>
                      <div className="flex items-center gap-1.5 shrink-0">
                        <Badge variant={priorityVariant(lead.priority)}>{lead.priority || "PENDING"}</Badge>
                      </div>
                    </div>
                    <div className="flex flex-wrap items-center gap-x-4 gap-y-1 text-sm">
                      <span className="font-semibold text-primary">{lead.score || "-"}/100</span>
                      {lead.rating != null && (
                        <span className="flex items-center gap-1 text-muted-foreground">
                          <Star className="w-3.5 h-3.5 text-amber-500 fill-amber-500" />
                          {lead.rating} ({lead.review_count || 0})
                        </span>
                      )}
                      {lead.phone && <span className="text-muted-foreground">{lead.phone}</span>}
                    </div>
                    <div className="flex items-center justify-between pt-1">
                      <div className="flex items-center gap-2">
                        {lead.website && (
                          <a href={lead.website} target="_blank" rel="noreferrer" className="inline-flex items-center gap-1 text-xs text-primary hover:underline">
                            <ExternalLink className="w-3 h-3" />
                            Website
                          </a>
                        )}
                      </div>
                      <Link href={`/leads/${lead.id}`}>
                        <Button variant="outline" size="sm" className="gap-1.5">
                          <Eye className="w-3.5 h-3.5" />
                          View
                        </Button>
                      </Link>
                    </div>
                  </div>
                ))}
              </div>
            </CardContent>
          )}
          {isComplete && job.leads.length === 0 && (
            <CardContent>
              <p className="text-sm text-muted-foreground">
                No businesses were generated for this search. Try a different business type or city.
              </p>
            </CardContent>
          )}
        </Card>
      )}
    </div>
  );
}