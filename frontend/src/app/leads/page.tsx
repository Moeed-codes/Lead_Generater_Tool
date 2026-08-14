import Link from "next/link";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Users, Eye, TrendingUp } from "lucide-react";
import { DeleteLeadButton } from "@/components/DeleteLeadButton";
import { API_URL } from "@/lib/config";

type Lead = { id: number; business_name: string; score: number | null; priority: string | null; status: string };

const priorityVariant = (p: string): "destructive" | "default" | "secondary" => {
  if (p === 'HOT') return 'destructive';
  if (p === 'HIGH') return 'default';
  return 'secondary';
};

const statusColor = (s: string): string => {
  if (s === 'WON') return 'text-emerald-500 border-emerald-500/30 bg-emerald-500/10';
  if (s === 'NEW') return 'text-blue-500 border-blue-500/30 bg-blue-500/10';
  return '';
};

export default async function LeadsPage() {
  let leads: Lead[] = [];
  try {
    const res = await fetch(`${API_URL}/api/leads`, { cache: "no-store" });
    if (res.ok) {
      leads = await res.json();
    }
  } catch (error) {
    console.error("Could not fetch leads", error);
  }

  const hotCount = leads.filter((l) => l.priority === 'HOT').length;

  return (
    <div className="space-y-6 max-w-6xl">
      <div className="flex items-end justify-between">
        <div>
          <h1 className="text-4xl font-bold tracking-tight flex items-center gap-3">
            <Users className="w-8 h-8 text-primary" />
            Leads CRM
          </h1>
          <p className="text-muted-foreground mt-1">Manage and track your AI-scored leads.</p>
        </div>
        {hotCount > 0 && (
          <span className="inline-flex items-center gap-2 rounded-full border border-orange-500/30 bg-orange-500/10 px-3 py-1 text-xs font-medium text-orange-500">
            <TrendingUp className="w-3.5 h-3.5" />
            {hotCount} hot lead{hotCount > 1 ? "s" : ""} ready
          </span>
        )}
      </div>

      <div className="rounded-xl border bg-card overflow-hidden shadow-sm">
        <Table>
          <TableHeader className="bg-muted/40">
            <TableRow>
              <TableHead className="px-4">Business Name</TableHead>
              <TableHead>Score</TableHead>
              <TableHead>Priority</TableHead>
              <TableHead>Status</TableHead>
              <TableHead className="text-right pr-4">Actions</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {leads.length === 0 ? (
              <TableRow>
                <TableCell colSpan={5} className="text-center py-16">
                  <div className="flex flex-col items-center gap-3">
                    <Users className="w-10 h-10 text-muted-foreground/40" />
                    <div className="text-muted-foreground">No leads yet. Start a search to discover businesses!</div>
                    <Link href="/search">
                      <Button variant="outline">Find Leads</Button>
                    </Link>
                  </div>
                </TableCell>
              </TableRow>
            ) : (
              leads.map((lead) => (
                <TableRow key={lead.id} className="hover:bg-muted/30">
                  <TableCell className="px-4 font-medium">{lead.business_name}</TableCell>
                  <TableCell>
                    <div className="flex items-center gap-2">
                      <div className="h-1.5 w-16 overflow-hidden rounded-full bg-muted">
                        <div
                          className="h-full rounded-full bg-gradient-to-r from-primary to-emerald-500"
                          style={{ width: `${Math.min(100, lead.score || 0)}%` }}
                        />
                      </div>
                      <span className="font-semibold text-sm">{lead.score || "-"}</span>
                      <span className="text-xs text-muted-foreground">/100</span>
                    </div>
                  </TableCell>
                  <TableCell>
                    <Badge variant={priorityVariant(lead.priority ?? "PENDING")}>
                      {lead.priority || "PENDING"}
                    </Badge>
                  </TableCell>
                  <TableCell>
                    <Badge variant="outline" className={`${statusColor(lead.status)}`}>
                      {lead.status}
                    </Badge>
                  </TableCell>
                  <TableCell className="text-right pr-4">
                    <div className="flex items-center justify-end gap-1.5">
                      <Link href={`/leads/${lead.id}`}>
                        <Button variant="outline" size="sm" className="gap-1.5">
                          <Eye className="w-3.5 h-3.5" />
                          View
                        </Button>
                      </Link>
                      <DeleteLeadButton leadId={lead.id} leadName={lead.business_name} />
                    </div>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </div>
    </div>
  );
}