// Pilot A for #1108 in Structurizr DSL: the same contexts, imports and flows as a-context-map/model.c4.
workspace "wfctl contexts" {
    !identifiers flat

    model {
        properties {
            "structurizr.groupSeparator" "/"
        }
        arch = softwareSystem "Architecture records" {
            tags "stable"
            properties {
                key arch
                kind context
                package arch
            }
        }
        core = softwareSystem "core (shared)" {
            tags "stable"
            properties {
                key core
                kind shared
                package core
            }
        }
        tracker = softwareSystem "tracker (shared)" {
            tags "stable"
            properties {
                key tracker
                kind shared
                package tracker
            }
        }
        install = softwareSystem "Install and drift" {
            tags "stable"
            properties {
                key install
                kind context
                package install
            }
        }
        guard = softwareSystem "Worktree guard" {
            tags "volatile"
            properties {
                key guard
                kind context
                package guard
            }
        }
        evidence = softwareSystem "Evidence and derivation" {
            tags "volatile"
            properties {
                key evidence
                kind context
                package evidence
            }
        }
        session = softwareSystem "Session continuity" {
            tags "volatile"
            properties {
                key session
                kind context
                package session
            }
        }
        design = softwareSystem "Design method" {
            tags "volatile,nocode"
            properties {
                key design
                kind context
                package design
            }
        }
        attention = softwareSystem "Attention" {
            tags "volatile,nocode"
            properties {
                key attention
                kind context
                package attention
            }
        }
        speckit = softwareSystem "Spec Kit" {
            properties {
                key speckit
            }
        }
        workmux = softwareSystem "workmux" {
            properties {
                key workmux
            }
        }
        host = softwareSystem "Agent host" {
            properties {
                key host
            }
        }
        repo = softwareSystem "Consumer repo" {
            properties {
                key repo
            }
        }
        trackers = softwareSystem "Trackers" {
            properties {
                key trackers
            }
        }
        upstream = softwareSystem "Upstream projects" {
            properties {
                key upstream
            }
        }

        arch -> core "_io, _md, _paths" "" "imports"
        core -> tracker "_tracker" "" "imports"
        evidence -> arch "arch" "" "imports"
        evidence -> core "_io, _md, _paths" "" "imports"
        evidence -> tracker "_tracker" "" "imports"
        guard -> core "_paths" "" "imports"
        guard -> evidence "" "" "imports"
        session -> core "" "" "imports"
        session -> evidence "" "" "imports"
        session -> tracker "_tracker" "" "imports"
        tracker -> core "" "" "imports"

        speckit -> evidence "steps and templates"
        design -> speckit "design.md, reviews around its steps"
        design -> arch "proposes records"
        arch -> evidence "obligations"
        design -> install "skill source"
        evidence -> session "status payload"
        evidence -> attention "status payload"
        workmux -> session "lifecycle hooks"
        workmux -> install "post_create"
        workmux -> attention "agent state"
        host -> session "session id"
        repo -> evidence "verify command"
        install -> repo "writes files"
        trackers -> attention "issue and pull request state"
        upstream -> design "derived skills and scripts"
        host -> guard "each shell command, before it runs"
        workmux -> guard "the worktrees git knows about"
        evidence -> guard "the checks a PR must pass"
    }

    views {
        systemLandscape contextMap {
            include *
            exclude relationship.tag==imports
            autoLayout lr
        }
        systemLandscape stability {
            include element.tag==stable element.tag==volatile
            exclude relationship.tag!=imports
            autoLayout tb
        }
    }
}
