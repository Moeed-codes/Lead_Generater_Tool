import Link from 'next/link';
import { LayoutDashboard, Search, Users, Settings } from 'lucide-react';

export function Sidebar() {
  return (
    <div className="w-64 border-r bg-card flex flex-col">
      <div className="p-6">
        <h2 className="text-xl font-bold tracking-tight text-primary">DevVerse AI</h2>
      </div>
      <nav className="flex-1 px-4 space-y-2 mt-4">
        <Link href="/" className="flex items-center space-x-3 px-3 py-2 rounded-md hover:bg-accent hover:text-accent-foreground text-sm font-medium transition-colors">
          <LayoutDashboard className="w-4 h-4" />
          <span>Dashboard</span>
        </Link>
        <Link href="/search" className="flex items-center space-x-3 px-3 py-2 rounded-md hover:bg-accent hover:text-accent-foreground text-sm font-medium transition-colors">
          <Search className="w-4 h-4" />
          <span>Find Leads</span>
        </Link>
        <Link href="/leads" className="flex items-center space-x-3 px-3 py-2 rounded-md hover:bg-accent hover:text-accent-foreground text-sm font-medium transition-colors">
          <Users className="w-4 h-4" />
          <span>Leads CRM</span>
        </Link>
        <Link href="/settings" className="flex items-center space-x-3 px-3 py-2 rounded-md hover:bg-accent hover:text-accent-foreground text-sm font-medium transition-colors">
          <Settings className="w-4 h-4" />
          <span>Settings</span>
        </Link>
      </nav>
    </div>
  );
}
