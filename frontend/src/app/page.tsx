import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Users, Flame, Clock, CheckCircle, TrendingUp, CircleDollarSign, AlertTriangle } from "lucide-react";
import { API_URL } from "@/lib/config";

type Lead = { id: number; priority: string; status: string; score: number };

export default async function DashboardPage() {
  const stats = {
    total_leads: 0,
    hot_leads: 0,
    high_priority: 0,
    medium_priority: 0,
    contacted: 0,
    won: 0
  };

  try {
    const res = await fetch(`${API_URL}/api/leads`, { cache: "no-store" });
    if (res.ok) {
      const leads: Lead[] = await res.json();
      stats.total_leads = leads.length;
      stats.hot_leads = leads.filter((l) => l.priority === 'HOT').length;
      stats.high_priority = leads.filter((l) => l.priority === 'HIGH').length;
      stats.medium_priority = leads.filter((l) => l.priority === 'MEDIUM').length;
      stats.contacted = leads.filter((l) => l.status === 'CONTACTED').length;
      stats.won = leads.filter((l) => l.status === 'WON').length;
    }
  } catch (error) {
    console.error("Could not fetch leads stats", error);
  }

  const cards = [
    {
      title: "Total Leads",
      value: stats.total_leads,
      icon: Users,
      iconClass: "bg-primary/10 text-primary",
      footer: "All discovered businesses"
    },
    {
      title: "Hot Leads",
      value: stats.hot_leads,
      icon: Flame,
      iconClass: "bg-orange-500/10 text-orange-500",
      footer: "Ready to call",
      highlight: stats.hot_leads > 0
    },
    {
      title: "Contacted",
      value: stats.contacted,
      icon: Clock,
      iconClass: "bg-blue-500/10 text-blue-500",
      footer: "In active outreach"
    },
    {
      title: "Won Clients",
      value: stats.won,
      icon: CheckCircle,
      iconClass: "bg-emerald-500/10 text-emerald-500",
      footer: "Closed deals"
    }
  ];

  const pipeline = [
    { label: "High Priority", value: stats.high_priority, color: "bg-primary" },
    { label: "Medium Priority", value: stats.medium_priority, color: "bg-amber-500" },
    { label: "Hot (Call Today)", value: stats.hot_leads, color: "bg-orange-500" },
  ];
  const totalPipeline = Math.max(1, stats.high_priority + stats.medium_priority + stats.hot_leads);

  return (
    <div className="space-y-8 max-w-6xl">
      <div className="flex items-end justify-between">
        <div>
          <h1 className="text-4xl font-bold tracking-tight">Dashboard</h1>
          <p className="text-muted-foreground mt-1">Your AI lead pipeline at a glance.</p>
        </div>
        <span className="inline-flex items-center gap-2 rounded-full border border-primary/20 bg-primary/10 px-3 py-1 text-xs font-medium text-primary">
          <TrendingUp className="w-3.5 h-3.5" />
          Live
        </span>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {cards.map((c) => (
          <Card key={c.title} className="relative overflow-hidden group">
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <CardTitle className="text-sm font-medium text-muted-foreground">{c.title}</CardTitle>
              <span className={`flex h-9 w-9 items-center justify-center rounded-xl ${c.iconClass}`}>
                <c.icon className="h-4.5 w-4.5" />
              </span>
            </CardHeader>
            <CardContent>
              <div className={`text-3xl font-bold ${c.highlight ? "text-orange-500" : ""}`}>{c.value}</div>
              <p className="text-xs text-muted-foreground mt-1">{c.footer}</p>
            </CardContent>
            <div className="absolute inset-x-0 bottom-0 h-px bg-gradient-to-r from-transparent via-primary/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity" />
          </Card>
        ))}
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <CircleDollarSign className="w-4 h-4 text-emerald-500" />
              Pipeline Overview
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="h-3 w-full overflow-hidden rounded-full bg-muted">
              <div className="h-full w-full rounded-full bg-gradient-to-r from-amber-500 via-orange-500 to-emerald-500" style={{ width: `${Math.min(100, totalPipeline * 15)}%` }} />
            </div>
            <div className="grid grid-cols-3 gap-2">
              {pipeline.map((p) => (
                <div key={p.label} className="rounded-lg border bg-muted/30 p-3 text-center">
                  <div className="text-2xl font-bold">{p.value}</div>
                  <div className="text-xs text-muted-foreground mt-1">{p.label}</div>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card className="bg-gradient-to-br from-primary/5 via-transparent to-transparent border-primary/10">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <AlertTriangle className="w-4 h-4 text-amber-500" />
              Next Best Action
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-3 text-sm">
            <div className="rounded-lg border border-primary/20 bg-primary/5 p-4">
              <p className="font-semibold text-primary">{stats.hot_leads > 0 ? `Call ${stats.hot_leads} hot lead${stats.hot_leads > 1 ? "s" : ""} today` : "Complete a lead search to get started"}</p>
              <p className="text-muted-foreground mt-1">Hot leads score 90+ and are ready for a fast outreach call.</p>
            </div>
            <div className="rounded-lg border bg-muted/30 p-4">
              <p className="font-semibold">{stats.total_leads > 0 ? `${stats.total_leads} leads in your CRM` : "No leads yet"}</p>
              <p className="text-muted-foreground mt-1">Run a new search on the Find Leads page to grow your pipeline.</p>
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}